from typing import Tuple

from django.utils import timezone
from rest_framework import serializers
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.tokens import RefreshToken

User = get_user_model()
class LoginSerializer(serializers.Serializer):
    username = serializers.CharField(required=True)
    password = serializers.CharField(required=True, write_only=True)

    def validate(self , data):
        username = data.get('username')
        password = data.get('password')

        if not username or not password:
            raise serializers.ValidationError(
                {"error" : "Username and password are required to log in."}
            )

        try :
            user = User.objects.get(username=username)
            self.context['user'] = user
            if not user.check_password(password):
                raise serializers.ValidationError(
                    {"error" : "Invalid Username or password."}
                )

        except User.DoesNotExist:
            raise serializers.ValidationError(
                {"error" : "Invalid Username or password."}
            )

        return data

    def save(self) -> Tuple[User, str , str] :
        token = RefreshToken.for_user(self.context['user'])
        self.context['user'].last_login =  timezone.now()
        self.context['user'].save()
        return self.context['user'] , str(token.access_token) , str(token)