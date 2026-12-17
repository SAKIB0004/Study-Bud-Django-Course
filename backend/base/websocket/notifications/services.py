from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer


def send_admin_notification(data):
    channel_layer = get_channel_layer()

    print("NOTIFICATION SENDER CALLED")
    print("NOTIFICATION PAYLOAD:", data)
    print("CHANNEL GROUP:", "root_admin_notifications")

    async_to_sync(channel_layer.group_send)(
        "root_admin_notifications",
        {
            "type": "send_notification",
            "data": data,
        }
    )


    print("NOTIFICATION GROUP SEND COMPLETED")