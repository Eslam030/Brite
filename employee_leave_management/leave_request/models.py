from django.db import models
from .enums_choices import LeaveRequestTypes  , LeaveRequestStatus

class LeaveRequest(models.Model):

    employee = models.ForeignKey('employee.Employee', on_delete=models.CASCADE)
    leave_type = models.CharField(max_length=10, choices=LeaveRequestTypes.choices)
    start_date = models.DateField()
    end_date = models.DateField()
    status = models.CharField(max_length=20, choices=LeaveRequestStatus.choices,
                              default=LeaveRequestStatus.PENDING)

    def __str__(self):
        return f"{self.employee.name} - {self.leave_type} ({self.start_date} to {self.end_date})"