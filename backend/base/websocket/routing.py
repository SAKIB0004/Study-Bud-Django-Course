from django.urls import path

from base.websocket.consumers import AdminNotificationConsumer


websocket_urlpatterns = [
    path("ws/notifications/", AdminNotificationConsumer.as_asgi(),),
]
