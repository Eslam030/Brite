from typing import Optional
from django.conf import settings
from rest_framework_simplejwt.authentication import JWTAuthentication , AuthUser
from users.context import set_current_user
from rest_framework.request import Request
from rest_framework_simplejwt.tokens import Token


class CookiesAuthentication(JWTAuthentication):

    def get_raw_token(self , request):
        cookie_name = settings.REST_FRAMEWORK.get('AUTH_COOKIE')
        if not cookie_name :
            return None
        return request.COOKIES.get(cookie_name)


    def authenticate(self, request: Request) -> Optional[tuple[AuthUser, Token]]:

        raw_token = self.get_raw_token(request)
        if raw_token is None:
            return None

        validated_token = self.get_validated_token(raw_token)
        user = self.get_user(validated_token)
        set_current_user(user)
        return user, validated_token
