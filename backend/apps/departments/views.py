from django.db.models import Count
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from apps.common.permissions import IsAdminOrHR

from .models import Department, Designation
from .serializers import DepartmentSerializer, DesignationSerializer


class DepartmentViewSet(viewsets.ModelViewSet):
    queryset = Department.objects.all().annotate(employee_count=Count("employees"))
    serializer_class = DepartmentSerializer
    search_fields = ("name", "code")
    ordering_fields = ("name", "created_at")

    def get_permissions(self):
        if self.action in ("list", "retrieve"):
            return [IsAuthenticated()]
        return [IsAdminOrHR()]


class DesignationViewSet(viewsets.ModelViewSet):
    queryset = Designation.objects.select_related("department").all()
    serializer_class = DesignationSerializer
    filterset_fields = ("department",)
    search_fields = ("title",)
    ordering_fields = ("title", "level")

    def get_permissions(self):
        if self.action in ("list", "retrieve"):
            return [IsAuthenticated()]
        return [IsAdminOrHR()]
