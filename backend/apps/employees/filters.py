from django_filters import rest_framework as filters

from .models import Employee


class EmployeeFilter(filters.FilterSet):
    department = filters.UUIDFilter(field_name="department__id")
    designation = filters.UUIDFilter(field_name="designation__id")
    manager = filters.UUIDFilter(field_name="manager__id")
    status = filters.CharFilter(field_name="status")
    joined_after = filters.DateFilter(field_name="date_of_joining", lookup_expr="gte")
    joined_before = filters.DateFilter(field_name="date_of_joining", lookup_expr="lte")

    class Meta:
        model = Employee
        fields = ("department", "designation", "manager", "status")
