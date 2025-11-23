from django.urls import path
from .views import ListCreateLeaveRequestView , LeaveRequestDetailView

urlpatterns = [
    path('' , ListCreateLeaveRequestView.as_view() , name='leave-requests' ),
    path('<int:id>/' , LeaveRequestDetailView.as_view() , name='leave-request-detail' )
]