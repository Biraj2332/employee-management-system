from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from apps.common.permissions import IsAdminOrHR, Roles

from .filters import EmployeeFilter
from .models import Employee, EmployeeDocument
from .serializers import (
    EmployeeCreateSerializer,
    EmployeeDocumentSerializer,
    EmployeeSerializer,
)


class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = (
        Employee.objects.select_related("user", "department", "designation", "manager__user")
        .prefetch_related("documents")
        .all()
    )
    filterset_class = EmployeeFilter
    search_fields = (
        "employee_code", "user__email", "user__first_name", "user__last_name", "phone",
    )
    ordering_fields = ("employee_code", "date_of_joining", "base_salary")

    def get_serializer_class(self):
        if self.action == "create":
            return EmployeeCreateSerializer
        return EmployeeSerializer

    def get_permissions(self):
        if self.action in ("create", "destroy", "update", "partial_update"):
            return [IsAdminOrHR()]
        return [IsAuthenticated()]

    def get_queryset(self):
        qs = super().get_queryset()
        user = self.request.user
        if user.is_superuser or user.role in (Roles.ADMIN, Roles.HR):
            return qs
        if user.role == Roles.MANAGER:
            return qs.filter(manager__user=user) | qs.filter(user=user)
        return qs.filter(user=user)

    @action(detail=False, methods=["get"], url_path="me")
    def me(self, request):
        try:
            employee = request.user.employee
        except Employee.DoesNotExist:
            return Response({"detail": "No employee profile."}, status=404)
        return Response(EmployeeSerializer(employee).data)


class EmployeeDocumentViewSet(viewsets.ModelViewSet):
    queryset = EmployeeDocument.objects.select_related("employee__user").all()
    serializer_class = EmployeeDocumentSerializer
    filterset_fields = ("employee", "doc_type")

    def get_permissions(self):
        if self.action in ("create", "destroy", "update", "partial_update"):
            return [IsAdminOrHR()]
        return [IsAuthenticated()]
