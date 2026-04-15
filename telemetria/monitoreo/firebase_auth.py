from firebase_admin import auth
from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed

class FirebaseAuthentication(BaseAuthentication):

    def authenticate(self, request):
        token = request.headers.get('Authorization')

        if not token:
            return None

        try:
            token = token.split(" ")[1]
            decoded_token = auth.verify_id_token(token)
            return (decoded_token, None)
        except Exception:
            raise AuthenticationFailed("Token inválido")