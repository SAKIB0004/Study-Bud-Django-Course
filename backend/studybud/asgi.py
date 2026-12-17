import os

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "studybud.settings")

from django.core.asgi import get_asgi_application

# Initialize Django before importing consumers
django_asgi_app = get_asgi_application()

from channels.routing import ProtocolTypeRouter, URLRouter
from channels.security.websocket import OriginValidator

from base.websocket.routing import websocket_urlpatterns


application = ProtocolTypeRouter({
    "http": django_asgi_app,

    "websocket": OriginValidator(
        URLRouter(websocket_urlpatterns),
        [
            "http://localhost:5001",
            "http://127.0.0.1:5001",
        ],
    ),
})
