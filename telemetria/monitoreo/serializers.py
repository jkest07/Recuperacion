from rest_framework import serializers

# 🔹 Registro
class RegisterSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(min_length=6)
    role = serializers.ChoiceField(choices=['admin', 'sensor'])


# 🔹 Login
class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField()


# 🔹 Ingesta de telemetría
class TelemetriaSerializer(serializers.Serializer):
    id_servidor = serializers.CharField()
    cpu = serializers.FloatField()
    ram = serializers.FloatField()
    temperatura = serializers.FloatField()