from firebase_admin import auth
from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed

class FirebaseAuthentication(BaseAuthentication):

    def authenticate(self, request):
        token = request.headers.get('Authorization')

        if not token:
            return None
        
        try:
            token = token.split(' ')[1]  # Remove 'Bearer' prefix
            decoded = auth.verify_id_token(token)
            return (decoded, None)
        except:
            raise AuthenticationFailed('Token Invalido')