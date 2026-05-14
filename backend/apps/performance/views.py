from rest_framework import viewsets
from rest_framework.exceptions import PermissionDenied
from rest_framework.permissions import IsAuthenticated

from apps.common.permissions import IsAdminHRorManager, Roles

from .models import PerformanceReview
from .serializers import PerformanceReviewSerializer


class PerformanceReviewViewSet(viewsets.ModelViewSet):
    queryset = PerformanceReview.objects.select_related(
        "employee__user", "reviewer"
    ).all()
    serializer_class = PerformanceReviewSerializer
    filterset_fields = ("employee", "period_year", "cycle", "rating")
    ordering_fields = ("period_year", "rating", "created_at")

    def get_permissions(self):
        if self.action in ("create", "update", "partial_update", "destroy"):
            return [IsAdminHRorManager()]
        return [IsAuthenticated()]

    def get_queryset(self):
        qs = super().get_queryset()
        user = self.request.user
        if user.is_superuser or user.role in (Roles.ADMIN, Roles.HR):
            return qs
        if user.role == Roles.MANAGER:
            return qs.filter(employee__manager__user=user) | qs.filter(employee__user=user)
        return qs.filter(employee__user=user)

    def perform_create(self, serializer):
        user = self.request.user
        employee = serializer.validated_data["employee"]
        if (user.role == Roles.MANAGER
                and (employee.manager is None or employee.manager.user_id != user.id)):
            raise PermissionDenied("Managers can only review their direct reports.")
        serializer.save(reviewer=user)
