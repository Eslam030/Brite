from rest_framework.generics import GenericAPIView
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken

from authentication.serializers import LoginSerializer
from users.serializers import UserSerializer

class LoginView(GenericAPIView):
    """
    A view to handle user login.
    """
    permission_classes = [AllowAny]
    def post(self, request, *args, **kwargs):
        serializer = LoginSerializer(data=request.data, context=self.get_serializer_context())
        serializer.is_valid(raise_exception=True)
        user, access_token, refresh_token = serializer.save()
        response = Response(UserSerializer(user).data)
        response.set_cookie(
            'access_token', access_token, httponly=True, secure=True
        )
        response.set_cookie(
            'refresh_token', refresh_token, httponly=True, secure=True
        )
        return response


class LogoutView(GenericAPIView):
    """
    A view to handle user logout.
    """

    def post(self, request, *args, **kwargs):
        response = Response({"detail": "Successfully logged out."})
        token = request.COOKIES.get('refresh_token')
        if token:
            try :
                token = RefreshToken(token)
                token.blacklist()
            except Exception:
                pass  # token is invalid or already blacklisted
        response.delete_cookie('access_token')
        response.delete_cookie('refresh_token')

        return response