from channels.generic.websocket import AsyncWebsocketConsumer
import json

class AlertasConsumer(AsyncWebsocketConsumer):

    async def connect(self):
        print("🟢 INTENTANDO CONEXIÓN")

        self.group_name = "alertas"

        await self.channel_layer.group_add(
            self.group_name,
            self.channel_name
        )

        await self.accept()  # 👈 SI FALTA ESTO → conexión cerrada

        print("🟢 CONECTADO OK")

    async def disconnect(self, close_code):
        print("🔴 DESCONECTADO")

    async def enviar_alerta(self, event):
        print("📩 ALERTA:", event)

        await self.send(text_data=json.dumps(event["mensaje"]))