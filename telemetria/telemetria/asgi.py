import os
import django
from channels.routing import ProtocolTypeRouter, URLRouter
from django.core.asgi import get_asgi_application
from channels.auth import AuthMiddlewareStack
import monitoreo.routing

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'telemetria.settings')
django.setup()

application = ProtocolTypeRouter({
    "http": get_asgi_application(),
    "websocket": AuthMiddlewareStack(
        URLRouter(
            monitoreo.routing.websocket_urlpatterns
        )
    ),
})