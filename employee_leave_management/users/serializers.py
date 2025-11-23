from django.contrib.auth import get_user_model
from rest_framework import serializers
from utils.mails.send_user_creation_mail import send_user_creation_mail

from utils.functions.password_generation import generate_random_password

User = get_user_model()




class UserCreateSerializer(serializers.ModelSerializer):
    group = serializers.CharField(write_only=True)

    def validate_group(self, value):
        from django.contrib.auth.models import Group
        try:
            group = Group.objects.get(name=value)
        except Group.DoesNotExist:
            raise serializers.ValidationError({"error" :
                   f"Group '{value}' does not exist. valid groups are employee , HR"}) #TODO we can make it dynamic by query the groups
        return group


    class Meta:
        model = User
        fields = ['id', 'username',  'email', 'first_name', 'last_name', 'group']

    def create(self, validated_data):
        password = generate_random_password()
        group = validated_data.pop('group')
        user = User.objects.create_user(
            email=validated_data['email'],
            first_name=validated_data.get('first_name', ''),
            last_name=validated_data.get('last_name', ''),
            username=validated_data['username'],
            password=password
        )
        user.groups.add(group)
        user.save()
        # we can enqueue this email sending task to a background worker like celery

        send_user_creation_mail(user, password)

        return user



class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'email', 'first_name', 'last_name' ]