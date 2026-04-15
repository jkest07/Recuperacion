# 🏗️ Arquitectura del Sistema - Monitoreo IoT

## 📌 Descripción General

Este proyecto es un sistema de monitoreo de servidores IoT desarrollado en Django + Django REST Framework + WebSockets (Channels), con integración a Firebase para autenticación y almacenamiento de datos.

---

## ⚙️ Arquitectura del Sistema

El sistema está dividido en 3 capas principales:

### 1. Capa de API REST (Django REST Framework)
Responsable de:

- Registro de usuarios
- Inicio de sesión
- Recepción de telemetría (POST /ingesta/)
- Consulta de estado actual
- Generación de reportes analíticos

---

### 2. Capa de Procesamiento (Backend lógico)

En la vista `ingesta` se realiza:

- Recepción de datos del sensor
- Validación de métricas:
  - CPU > 90%
  - Temperatura > 75°C
- Detección de anomalías
- Cálculo de estado del servidor

📌 Si existe una anomalía:
- Se marca el registro como crítico
- Se genera un mensaje de alerta

---

### 3. Capa de Comunicación en Tiempo Real (WebSockets)

Se implementó Django Channels.

Flujo:

1. El sensor envía datos a `/api/telemetria/ingesta/`
2. Si hay anomalía:
   - Se ejecuta `channel_layer.group_send`
3. El WebSocket envía el mensaje al grupo `alertas`
4. Los administradores reciben la alerta en tiempo real

---

## 📊 Cálculo de Promedios (Vista Analítica)

En `reporte_servidor`:

- Se recorren los registros del servidor
- Se calcula:
  - Promedio de CPU
  - Temperatura máxima
  - Conteo de anomalías

### Fórmula utilizada:

- Promedio CPU:
CPU_promedio = suma_cpu / número_de_registros

---

## 🔌 Comunicación POST → WebSocket

El flujo es:
POST /ingesta
↓
Validación de datos
↓
Detección de anomalía
↓
group_send("alertas")
↓
Consumer WebSocket
↓
Frontend en tiempo real

---

## 🧠 Tecnologías usadas

- Django 5
- Django REST Framework
- Django Channels
- Firebase Admin SDK
- WebSockets
- Postman (testing)

---

## 🚀 Conclusión

El sistema permite monitoreo en tiempo real de servidores, detectando anomalías críticas y notificando inmediatamente a los administradores mediante WebSockets.