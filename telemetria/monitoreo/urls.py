from django.urls import path
from .views import *

urlpatterns = [
    path('register/', register_usuario),
    path('login/', login_usuario),

    path('telemetria/ingesta/', ingesta),
    path('telemetria/estado/', estado_actual),
    path('telemetria/reporte/<str:id_servidor>/', reporte_servidor),
]