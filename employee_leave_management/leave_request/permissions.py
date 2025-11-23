from rest_framework.permissions import BasePermission


class UpdateLeaveRequestPermission(BasePermission):
    """
    Custom permission to only allow users with specific permissions to update leave requests.
    """

    def has_permission(self, request, view):
        if request.method in ['PUT', 'PATCH']:
            return request.user.has_perm('leave_request.change_leaverequest')
        return True


class CreateLeaveRequestPermission(BasePermission):
    """
    Custom permission to only allow users with specific permissions to create leave requests.
    """

    def has_permission(self, request, view):
        if request.method == 'POST':
            return request.user.has_perm('leave_request.add_leaverequest')
        return True

class ViewLeaveRequestPermission(BasePermission):
    """
    Custom permission to only allow users with specific permissions to view leave requests.
    """

    def has_permission(self, request, view):
        if request.method == 'GET':
            return request.user.has_perm('leave_request.view_leaverequest')
        return True