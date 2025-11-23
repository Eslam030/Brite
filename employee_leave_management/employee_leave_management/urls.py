from django.contrib import admin
from django.urls import path , include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/leaves/', include('leave_request.urls')),
    path('api/employees/', include('employee.urls')),
    path('api/auth/', include('authentication.urls')),
    path('api/users/', include('users.urls')),
]
