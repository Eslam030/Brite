from django.db import models

class LeaveRequestTypes(models.TextChoices):
    SICK = 'sick', 'Sick Leave'
    CASUAL = 'casual', 'Casual Leave'
    ANNUAL = 'annual', 'Annual Leave'


class LeaveRequestStatus(models.TextChoices):
    PENDING = 'pending', 'Pending'
    APPROVED = 'approved', 'Approved'
    REJECTED = 'rejected', 'Rejected'
