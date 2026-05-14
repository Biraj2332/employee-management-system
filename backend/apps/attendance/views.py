from django.utils import timezone
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from apps.common.permissions import IsAdminHRorManager, Roles
from apps.employees.models import Employee

from .models import Attendance
from .serializers import AttendanceSerializer


class AttendanceViewSet(viewsets.ModelViewSet):
    queryset = Attendance.objects.select_related("employee__user").all()
    serializer_class = AttendanceSerializer
    filterset_fields = ("employee", "status", "date")
    ordering_fields = ("date", "check_in")

    def get_permissions(self):
        if self.action in ("destroy", "update", "partial_update"):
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

    def _self_employee(self) -> Employee:
        try:
            return self.request.user.employee
        except Employee.DoesNotExist as exc:
            raise ValidationError("No employee profile linked to this user.") from exc

    @action(detail=False, methods=["post"], url_path="check-in")
    def check_in(self, request):
        emp = self._self_employee()
        today = timezone.localdate()
        att, created = Attendance.objects.get_or_create(
            employee=emp, date=today,
            defaults={"check_in": timezone.now(), "status": Attendance.Status.PRESENT},
        )
        if not created and att.check_in:
            return Response({"detail": "Already checked in."}, status=status.HTTP_400_BAD_REQUEST)
        if not created:
            att.check_in = timezone.now()
            att.save(update_fields=["check_in"])
        return Response(AttendanceSerializer(att).data, status=status.HTTP_201_CREATED)

    @action(detail=False, methods=["post"], url_path="check-out")
    def check_out(self, request):
        emp = self._self_employee()
        today = timezone.localdate()
        try:
            att = Attendance.objects.get(employee=emp, date=today)
        except Attendance.DoesNotExist:
            return Response({"detail": "No check-in recorded for today."},
                            status=status.HTTP_400_BAD_REQUEST)
        att.check_out = timezone.now()
        att.save(update_fields=["check_out"])
        return Response(AttendanceSerializer(att).data)
