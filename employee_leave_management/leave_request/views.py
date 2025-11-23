from rest_framework.generics import ListCreateAPIView, UpdateAPIView

from .permissions import CreateLeaveRequestPermission, ViewLeaveRequestPermission , UpdateLeaveRequestPermission
from .serializers import LeaveRequestSerializer, LeaveRequestUpdateSerializer
from .models import LeaveRequest

class ListCreateLeaveRequestView(ListCreateAPIView):
    serializer_class = LeaveRequestSerializer
    queryset = LeaveRequest.objects.all().order_by('id')
    permission_classes = [CreateLeaveRequestPermission & ViewLeaveRequestPermission]

    def filter_queryset(self, queryset):
        filters = self.request.query_params
        allowed_filters = ['employee_id' , 'status' , 'leave_type']
        filter_mapper = {
            'employee_id': 'employee__id',
            'status': 'status',
            'leave_type': 'leave_type',
        }

        for key, value in filters.items():
            if key in allowed_filters:
                queryset = queryset.filter(**{filter_mapper[key]: value})
        return queryset


    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)

    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)



class LeaveRequestDetailView (UpdateAPIView):
    serializer_class = LeaveRequestUpdateSerializer
    lookup_field = 'id'
    queryset = LeaveRequest.objects.all()
    permission_classes = [UpdateLeaveRequestPermission]

    def patch(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)

    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)


