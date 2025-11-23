from django.urls import path
from .views import SyncEmployeeDataView, ListCreateEmployeeView

urlpatterns = [
    path('sync/' , SyncEmployeeDataView.as_view() , name='sync-employees' ),
    path('', ListCreateEmployeeView.as_view(), name='employee-list-create'),
]