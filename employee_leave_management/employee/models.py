from django.db import models

class Employee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    company_id = models.IntegerField()
    joining_date = models.DateField()

    class Meta:
        permissions = [
            ('sync_employee_data' , 'Can sync employee data from external system'),
        ]

    def __str__(self):
        return self.name