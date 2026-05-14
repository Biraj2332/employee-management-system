from rest_framework import serializers

from .models import PerformanceReview


class PerformanceReviewSerializer(serializers.ModelSerializer):
    employee_name = serializers.CharField(source="employee.user.full_name", read_only=True)
    reviewer_email = serializers.CharField(source="reviewer.email", read_only=True)

    class Meta:
        model = PerformanceReview
        fields = ("id", "employee", "employee_name", "reviewer", "reviewer_email",
                  "period_year", "cycle", "rating", "strengths", "improvements",
                  "goals", "comments", "created_at", "updated_at")
        read_only_fields = ("id", "reviewer", "reviewer_email",
                            "employee_name", "created_at", "updated_at")
