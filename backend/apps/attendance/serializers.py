from rest_framework import serializers

from .models import Attendance


class AttendanceSerializer(serializers.ModelSerializer):
    employee_code = serializers.CharField(source="employee.employee_code", read_only=True)
    employee_name = serializers.CharField(source="employee.user.full_name", read_only=True)
    hours_worked = serializers.FloatField(read_only=True)

    class Meta:
        model = Attendance
        fields = ("id", "employee", "employee_code", "employee_name", "date",
                  "check_in", "check_out", "status", "remarks", "hours_worked",
                  "created_at", "updated_at")
        read_only_fields = ("id", "created_at", "updated_at",
                            "employee_code", "employee_name", "hours_worked")
