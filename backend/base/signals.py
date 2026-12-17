
import logging

from django.db.models.signals import post_save
from django.dispatch import receiver

from base.models import User
from base.websocket.notifications.services import send_admin_notification

logger = logging.getLogger(__name__)


@receiver(post_save, sender=User)
def notify_admin_on_user_registration(sender, instance, created, **kwargs):

    if not created:
        return

    notification_data = {
        "type": "user_registered",
        "title": "New User Registration",
        "message": f"{instance.name or instance.username} has registered.",
        "user_id": instance.id,
        "name": instance.name or instance.username,
        "username": instance.username,
        "email": instance.email,
    }

    try:
        send_admin_notification(notification_data)
        logger.info(
            "User registration notification sent for user ID %s",
            instance.id
        )
    except Exception:
        logger.exception(
            "Failed to send registration notification for user ID %s",
            instance.id
        )
