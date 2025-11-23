from rest_framework import serializers


class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        from .models import Employee
        model = Employee
        fields = ['id', 'name', 'email', 'company_id', 'joining_date']
