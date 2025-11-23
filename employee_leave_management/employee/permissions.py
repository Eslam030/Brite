from rest_framework.permissions import BasePermission


class SyncEmployeeDataPermission(BasePermission):
    """
    Custom permission to only allow super admin users to sync employee data.
    """

    def has_permission(self, request, view):
        return request.user.has_perm('employee.sync_employee_data')