from django.db import transaction
from rest_framework.generics import ListCreateAPIView
from .permissions import IsSuperAdminUser
from .serializers import UserSerializer, UserCreateSerializer
from django.contrib.auth import get_user_model

User = get_user_model()
# this will be for only super admin user
class ListCreateUserView (ListCreateAPIView):
    permission_classes = [IsSuperAdminUser]
    queryset = User.objects.all().order_by('id')

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return UserCreateSerializer
        return UserSerializer

    @transaction.atomic
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)
