from django.utils import timezone
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.exceptions import PermissionDenied, ValidationError
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from apps.common.permissions import IsAdminHRorManager, IsAdminOrHR, Roles
from apps.employees.models import Employee

from .models import LeaveRequest, LeaveType
from .serializers import LeaveDecisionSerializer, LeaveRequestSerializer, LeaveTypeSerializer


class LeaveTypeViewSet(viewsets.ModelViewSet):
    queryset = LeaveType.objects.all()
    serializer_class = LeaveTypeSerializer

    def get_permissions(self):
        if self.action in ("list", "retrieve"):
            return [IsAuthenticated()]
        return [IsAdminOrHR()]


class LeaveRequestViewSet(viewsets.ModelViewSet):
    queryset = LeaveRequest.objects.select_related(
        "employee__user", "leave_type", "decided_by"
    ).all()
    serializer_class = LeaveRequestSerializer
    filterset_fields = ("status", "employee", "leave_type")
    ordering_fields = ("start_date", "created_at")

    def get_permissions(self):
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
        try:
            employee = self.request.user.employee
        except Employee.DoesNotExist as exc:
            raise ValidationError("No employee profile linked to this user.") from exc
        serializer.save(employee=employee)

    @action(detail=True, methods=["post"], permission_classes=[IsAdminHRorManager])
    def decide(self, request, pk=None):
        leave: LeaveRequest = self.get_object()
        if leave.status != LeaveRequest.Status.PENDING:
            raise ValidationError("Leave request is not pending.")

        # MANAGER can only decide on their direct reports.
        user = request.user
        if (user.role == Roles.MANAGER
                and (leave.employee.manager is None or leave.employee.manager.user_id != user.id)):
            raise PermissionDenied("You can only decide leaves for your direct reports.")

        serializer = LeaveDecisionSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        leave.status = serializer.validated_data["decision"]
        leave.decision_note = serializer.validated_data.get("note", "")
        leave.decided_by = user
        leave.decided_at = timezone.now()
        leave.save(update_fields=["status", "decision_note", "decided_by", "decided_at", "updated_at"])
        return Response(LeaveRequestSerializer(leave).data, status=status.HTTP_200_OK)

    @action(detail=True, methods=["post"])
    def cancel(self, request, pk=None):
        leave: LeaveRequest = self.get_object()
        if leave.employee.user_id != request.user.id and request.user.role not in (Roles.ADMIN, Roles.HR):
            raise PermissionDenied("Cannot cancel another employee's leave.")
        if leave.status != LeaveRequest.Status.PENDING:
            raise ValidationError("Only pending requests can be cancelled.")
        leave.status = LeaveRequest.Status.CANCELLED
        leave.save(update_fields=["status", "updated_at"])
        return Response(LeaveRequestSerializer(leave).data)
