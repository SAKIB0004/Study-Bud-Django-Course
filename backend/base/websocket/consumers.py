from channels.generic.websocket import AsyncJsonWebsocketConsumer
from channels.db import database_sync_to_async

from django.contrib.auth import get_user_model

from rest_framework_simplejwt.tokens import AccessToken
from rest_framework_simplejwt.exceptions import TokenError

from urllib.parse import parse_qs

from base.models import Role


User = get_user_model()


class AdminNotificationConsumer(AsyncJsonWebsocketConsumer):

    GROUP_NAME = "root_admin_notifications"

    async def connect(self):
        # Read JWT from the WebSocket query string
        query_string = self.scope["query_string"].decode()
        params = parse_qs(query_string)

        token = params.get("token", [None])[0]
        params = dict(
            item.split("=", 1)
            for item in query_string.split("&")
            if "=" in item
        )

        token = params.get("token")

        if not token:
            await self.close(code=4401)
            return

        user = await self.get_authenticated_user(token)

        if not user:
            await self.close(code=4401)
            return

        if not user.is_active or not user.role:
            await self.close(code=4403)
            return

        if user.role.name != Role.ROOT_ADMIN:
            await self.close(code=4403)
            return

        self.scope["user"] = user

        await self.channel_layer.group_add(
            self.GROUP_NAME,
            self.channel_name
        )

        await self.accept()

        await self.send_json({
            "type": "connection_established",
            "message": "Connected to StudyBuddy admin notifications."
        })

    async def disconnect(self, close_code):
        if hasattr(self, "channel_name"):
            await self.channel_layer.group_discard(
                self.GROUP_NAME,
                self.channel_name
            )

    @database_sync_to_async
    def get_authenticated_user(self, raw_token):
        try:
            access_token = AccessToken(raw_token)

            user_id = access_token["user_id"]

            return (
                User.objects
                .select_related("role")
                .get(pk=user_id)
            )

        except (
            TokenError,
            User.DoesNotExist,
            KeyError,
            ValueError,
            TypeError,
        ):
            return None

    async def send_notification(self, event):
        print("CONSUMER RECEIVED:", event)
        await self.send_json(event["data"])
        print("MESSAGE SENT TO ADMIN BROWSER")
