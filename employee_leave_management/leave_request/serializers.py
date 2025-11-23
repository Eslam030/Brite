from rest_framework import serializers
from .models import LeaveRequest

class LeaveRequestSerializer(serializers.ModelSerializer):

    class Meta:
        model = LeaveRequest
        fields = ['id', 'employee', 'leave_type', 'start_date' , 'end_date', 'status']

    def validate(self, data):
        """
        Check that the start is before the end.
        """
        if data['start_date'] > data['end_date']:
            raise serializers.ValidationError(
                {"error" : "End date must be after start date."}
                                              )

        # check there is no overlapping leave request for the same employee

        if LeaveRequest.objects.filter(
            employee=data['employee'],
            start_date__lte=data['end_date'],
            end_date__gte=data['start_date']
        ).exists():
            raise serializers.ValidationError(
                {"error" : "There is an overlapping leave request for this employee."}
            )


        return data

class LeaveRequestUpdateSerializer (serializers.ModelSerializer):
    class Meta:
        model = LeaveRequest
        fields = ['status']

    def update(self, instance, validated_data):
        # Only allow status to be updated
        instance.status = validated_data.get('status', instance.status)
        instance.save()
        return instance