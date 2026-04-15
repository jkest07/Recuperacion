# 🏗️ Sistema de Monitoreo IoT - Backend

[![Django](https://img.shields.io/badge/Django-5.2.13-092E20?style=for-the-badge&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![Python](https://img.shields.io/badge/Python-3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)

## 📋 Índice

- [Descripción](#-descripción)
- [Características](#-características)
- [Tecnologías](#-tecnologías)
- [🚀 Instalación Rápida](#-instalación-rápida)
- [📡 API Endpoints](#-api-endpoints)
- [⚡ WebSockets en Tiempo Real](#-websockets-en-tiempo-real)
- [🔥 Configuración de Firebase](#-configuración-de-firebase)
- [📚 Documentación API](#-documentación-api)
- [🧪 Testing](#-testing)
- [🏗️ Arquitectura](#-arquitectura)
- [📈 Próximos Pasos](#-próximos-pasos)

## 🖥️ Descripción

Sistema backend para **monitoreo en tiempo real de servidores IoT**. Recibe telemetría (CPU, temperatura, etc.), detecta anomalías críticas (CPU >90%, Temp >75°C), almacena en **Firebase Firestore** y notifica **al instante vía WebSockets** a administradores.

Desarrollado con **Django 5 + REST Framework + Channels**.

## ✨ Características

- **Ingesta de telemetría** en tiempo real
- **Detección automática de anomalías** (CPU, Temp)
- **Notificaciones push** vía WebSockets
- **Reportes analíticos** por servidor
- **Autenticación Firebase**
- **Documentación interactiva** (Swagger)
- **Testing** con Postman/REST Client

## 🛠️ Tecnologías

| Frontend | Backend | Base de Datos | Real-time | Docs |
|----------|---------|---------------|-----------|------|
| - | Django 5.2.13, DRF 3.17 | Firebase Firestore | Django Channels 4.3 | Swagger (drf-yasg) |

**Dependencias principales** (`requirements.txt`):
```
Django==5.2.13
djangorestframework==3.17.1
channels==4.3.2
firebase_admin==7.4.0
drf-yasg==1.21.15
daphne==4.2.1
```

## 🚀 Instalación Rápida

1. **Clonar/Descargar** el proyecto
2. **Entorno virtual**:
   ```bash
   python -m venv venv
   venv\\Scripts\\activate  # Windows
   # source venv/bin/activate  # Linux/Mac
   ```
3. **Instalar dependencias**:
   ```bash
   pip install -r telemetria/requirements.txt
   ```
4. **Configurar Firebase** (ver sección abajo)
5. **Migraciones** (si usas Django models):
   ```bash
   cd telemetria
   python manage.py migrate
   ```
6. **Ejecutar servidor**:
   ```bash
   python manage.py runserver
   ```
   ✨ Abrir [http://127.0.0.1:8000/swagger/](http://127.0.0.1:8000/swagger/)

## 📡 API Endpoints

| Método | Endpoint | Descripción | Ejemplo |
|--------|----------|-------------|---------|
| `POST` | `/api/telemetria/ingesta/` | Envía datos sensor (CPU, Temp, etc.) | `{\"servidor\":\"SRV001\", \"cpu\":95, \"temperatura\":80}` |
| `GET` | `/api/telemetria/estado/` | Estado actual todos servidores | - |
| `GET` | `/api/telemetria/reporte/SRV001/` | Reporte analítico servidor | Promedio CPU, max Temp, anomalías |

**Ejemplo cURL ingesta**:
```bash
curl -X POST http://127.0.0.1:8000/api/telemetria/ingesta/ \
  -H "Content-Type: application/json" \
  -d "{\"servidor\":\"SRV001\",\"cpu\":92,\"temperatura\":78,\"memoria\":65}"
```

## ⚡ WebSockets en Tiempo Real

- **URL**: `ws://127.0.0.1:8000/ws/alertas-criticas/`
- **Mensajes**: Alertas críticas automáticas
- **Test**: Abrir `telemetria/test_ws.html`

Flujo: Ingesta → Anomalía detectada → `group_send('alertas')` → WebSocket broadcast.

## 🔥 Configuración de Firebase

1. Crear proyecto en [Firebase Console](https://console.firebase.google.com/)
2. Generar **Service Account Key** (`serviceAccountKey.json`)
3. Copiar a `telemetria/serviceAccountKey.json`
4. ✅ Inicialización automática en `firebase.py`

⚠️ **Producción**: Usa variables de entorno para credenciales.

## 📚 Documentación API

- **Swagger**: http://127.0.0.1:8000/swagger/
- **ReDoc**: http://127.0.0.1:8000/redoc/

Interactiva con ejemplos y pruebas directas.

## 🧪 Testing

- **REST**: `test.http` (VSCode REST Client)
- **WebSocket**: `telemetria/test_ws.html`
- **Postman**: `docs/postman_collection.json`
- **Admin Django**: http://127.0.0.1:8000/admin/

## 🏗️ Arquitectura

![Arquitectura](ARQUITECTURA.md)

**Capas principales**:
1. **API REST** → Ingesta/Consultas
2. **Procesamiento** → Validación + Anomalías
3. **WebSockets** → Notificaciones real-time

**Flujo crítico**:
```
Sensor IoT → POST /ingesta → Firebase → ¿Anomalía? → WS Alert → Admin
```

Ver [ARQUITECTURA.md](ARQUITECTURA.md) completa.

## 📈 Próximos Pasos

- [ ] Modelos Django para cache local
- [ ] Redis para Channel Layers (producción)
- [ ] Docker deployment
- [ ] Frontend Dashboard (React/Vue)
- [ ] Alertas multi-canal (Email, SMS)

## 🤝 Contribuir

1. Fork → Clone → Crea branch `feature/xxx`
2. Commits claros en español/inglés
3. PR a `main`

¡Gracias por contribuir al monitoreo IoT! 🚀

---

**Autor**: Sistema desarrollado para monitoreo industrial IoT  
**Licencia**: MIT
