from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from .serializers import RegisterSerializer, LoginSerializer, TelemetriaSerializer

from telemetria.firebase import db, auth
import requests

from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync



#  REGISTRO

@api_view(['POST'])
@authentication_classes([])
@permission_classes([AllowAny])
def register_usuario(request):

    serializer = RegisterSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    data = serializer.validated_data

    try:
        user = auth.create_user(
            email=data['email'],
            password=data['password']
        )

        db.collection('usuarios').document(user.uid).set({
            "email": data['email'],
            "role": data['role']
        })

        return Response({
            "message": "Usuario registrado",
            "uid": user.uid
        }, status=201)

    except Exception as e:
        return Response({"error": str(e)}, status=400)


#  LOGIN
@api_view(['POST'])
@authentication_classes([])
@permission_classes([AllowAny])
def login_usuario(request):

    serializer = LoginSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    data = serializer.validated_data

    API_KEY = "AIzaSyBNl_ZDarf4NOPZPRrTBGSFtoV-gHI8cgY"

    url = f"https://identitytoolkit.googleapis.com/v1/accounts:signInWithPassword?key={API_KEY}"

    payload = {
        "email": data['email'],
        "password": data['password'],
        "returnSecureToken": True
    }

    r = requests.post(url, json=payload)
    result = r.json()

    if 'idToken' in result:
        return Response({
            "token": result['idToken'],
            "email": result['email']
        })
    else:
        return Response(result, status=400)



#  INGESTA

@api_view(['POST'])
def ingesta(request):

    user = request.user

    # Validar usuario
    user_doc = db.collection('usuarios').document(user['uid']).get()

    if not user_doc.exists:
        return Response({"error": "Usuario no existe"}, status=404)

    if user_doc.to_dict().get('role') != 'sensor':
        return Response({"error": "Solo sensores pueden enviar datos"}, status=403)

    serializer = TelemetriaSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    data = serializer.validated_data

    cpu = data['cpu']
    temp = data['temperatura']
    ram = data['ram']
    servidor = data['id_servidor']

    #  detección de anomalías
    anomalia = False
    motivo = ""

    if cpu > 90:
        anomalia = True
        motivo += "CPU alta. "

    if temp > 75:
        anomalia = True
        motivo += "Temperatura crítica. "

    registro = {
        "servidor": servidor,
        "cpu": cpu,
        "temperatura": temp,
        "ram": ram,
        "anomalia": anomalia
    }

    db.collection('telemetria').add(registro)

    

    channel_layer = get_channel_layer()

    print("channel_layer:", channel_layer)

    if anomalia and channel_layer:
        print(" Enviando alerta...")

        async_to_sync(channel_layer.group_send)(
            "alertas",
            {
                "type": "enviar_alerta",
                "mensaje": {
                    "alerta": "CRITICA",
                    "servidor": servidor,
                    "motivo": motivo
                }
            }
        )

    return Response({"message": "Datos recibidos", "anomalia": anomalia})



#  ESTADO ACTUAL (OPTIMIZADO)

@api_view(['GET'])
def estado_actual(request):

    user = request.user

    user_doc = db.collection('usuarios').document(user['uid']).get()

    if not user_doc.exists:
        return Response({"error": "Usuario no existe"}, status=404)

    if user_doc.to_dict().get('role') != 'admin':
        return Response({"error": "Solo admin"}, status=403)

    docs = db.collection('telemetria') \
        .order_by('servidor') \
        .stream()

    servidores = {}

    for doc in docs:
        d = doc.to_dict()

        if 'servidor' not in d:
            continue

        servidores[d['servidor']] = d

    return Response(servidores)



#  REPORTE
@api_view(['GET'])
def reporte_servidor(request, id_servidor):

    user = request.user

    user_doc = db.collection('usuarios').document(user['uid']).get()

    if not user_doc.exists:
        return Response({"error": "Usuario no existe"}, status=404)

    if user_doc.to_dict().get('role') != 'admin':
        return Response({"error": "Solo admin"}, status=403)

    docs = db.collection('telemetria') \
        .where('servidor', '==', id_servidor) \
        .stream()

    total_cpu = 0
    count = 0
    temp_max = 0
    anomalias = 0

    for doc in docs:
        d = doc.to_dict()

        total_cpu += d.get('cpu', 0)
        count += 1

        if d.get('temperatura', 0) > temp_max:
            temp_max = d['temperatura']

        if d.get('anomalia'):
            anomalias += 1

    promedio = total_cpu / count if count > 0 else 0

    return Response({
        "cpu_promedio": promedio,
        "temperatura_max": temp_max,
        "total_registros": count,
        "contador_anomalias": anomalias
    })