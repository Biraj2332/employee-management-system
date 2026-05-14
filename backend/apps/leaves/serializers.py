from rest_framework import serializers

from .models import LeaveRequest, LeaveType


class LeaveTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = LeaveType
        fields = ("id", "name", "days_per_year", "paid", "created_at")
        read_only_fields = ("id", "created_at")


class LeaveRequestSerializer(serializers.ModelSerializer):
    employee_name = serializers.CharField(source="employee.user.full_name", read_only=True)
    leave_type_name = serializers.CharField(source="leave_type.name", read_only=True)
    days = serializers.IntegerField(read_only=True)
    decided_by_email = serializers.CharField(source="decided_by.email", read_only=True)

    class Meta:
        model = LeaveRequest
        fields = ("id", "employee", "employee_name", "leave_type", "leave_type_name",
                  "start_date", "end_date", "days", "reason", "status",
                  "decided_by", "decided_by_email", "decided_at", "decision_note",
                  "created_at", "updated_at")
        read_only_fields = ("id", "status", "decided_by", "decided_by_email",
                            "decided_at", "decision_note", "created_at", "updated_at",
                            "employee_name", "leave_type_name", "days")

    def validate(self, attrs):
        if attrs["end_date"] < attrs["start_date"]:
            raise serializers.ValidationError({"end_date": "Must be on or after start_date."})
        return attrs


class LeaveDecisionSerializer(serializers.Serializer):
    decision = serializers.ChoiceField(choices=("APPROVED", "REJECTED"))
    note = serializers.CharField(required=False, allow_blank=True, max_length=255)
