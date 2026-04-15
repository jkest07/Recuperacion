import firebase_admin
from firebase_admin import credentials, firestore, auth
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

ruta = os.path.join(BASE_DIR, 'serviceAccountKey.json')

cred = credentials.Certificate(ruta)
firebase_admin.initialize_app(cred)

db = firestore.client()