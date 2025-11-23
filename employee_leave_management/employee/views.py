import threading

from asgiref.sync import async_to_sync
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.generics import ListCreateAPIView
from .models import Employee
from .permissions import SyncEmployeeDataPermission
from .serializers import EmployeeSerializer
from .services import sync_employees
import asyncio

class ListCreateEmployeeView(ListCreateAPIView):
    serializer_class = EmployeeSerializer
    queryset = Employee.objects.all().order_by('id')


class SyncEmployeeDataView(APIView):
    """
    A view to sync employee data from an external HR system.
    """

    permission_classes = [SyncEmployeeDataPermission]


    def post(self, request, *args, **kwargs):
        # sync create, update employees from external system
        # sync_result = sync_employees()
        threading.Thread(target=sync_employees, daemon=True).start()

        return Response({
            "status": "sync started",
            "message": "Employee sync is running in the background."
        })












