from rest_framework import serializers

from .models import Department, Designation


class DesignationSerializer(serializers.ModelSerializer):
    department_name = serializers.CharField(source="department.name", read_only=True)

    class Meta:
        model = Designation
        fields = ("id", "title", "level", "department", "department_name", "created_at")
        read_only_fields = ("id", "created_at", "department_name")


class DepartmentSerializer(serializers.ModelSerializer):
    designations = DesignationSerializer(many=True, read_only=True)
    employee_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Department
        fields = ("id", "name", "code", "description", "designations",
                  "employee_count", "created_at", "updated_at")
        read_only_fields = ("id", "created_at", "updated_at", "employee_count")
