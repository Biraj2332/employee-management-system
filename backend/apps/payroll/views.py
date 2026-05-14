from decimal import Decimal

from django.db import transaction
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from apps.common.permissions import IsAdminOrHR, Roles
from apps.employees.models import Employee

from .models import PayPeriod, Payslip
from .serializers import GeneratePayrollSerializer, PayPeriodSerializer, PayslipSerializer


class PayPeriodViewSet(viewsets.ModelViewSet):
    queryset = PayPeriod.objects.all()
    serializer_class = PayPeriodSerializer
    filterset_fields = ("year", "month", "locked")

    def get_permissions(self):
        if self.action in ("list", "retrieve"):
            return [IsAuthenticated()]
        return [IsAdminOrHR()]


class PayslipViewSet(viewsets.ModelViewSet):
    queryset = Payslip.objects.select_related("employee__user", "period").all()
    serializer_class = PayslipSerializer
    filterset_fields = ("employee", "period")
    ordering_fields = ("created_at",)

    def get_permissions(self):
        if self.action in ("create", "update", "partial_update", "destroy", "generate"):
            return [IsAdminOrHR()]
        return [IsAuthenticated()]

    def get_queryset(self):
        qs = super().get_queryset()
        user = self.request.user
        if user.is_superuser or user.role in (Roles.ADMIN, Roles.HR):
            return qs
        return qs.filter(employee__user=user)

    @action(detail=False, methods=["post"], url_path="generate")
    def generate(self, request):
        """Generate payslips for ALL active employees for a given pay period."""
        serializer = GeneratePayrollSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        period: PayPeriod = serializer.validated_data["period"]
        tax_rate: Decimal = serializer.validated_data["tax_rate"]

        created = 0
        with transaction.atomic():
            employees = Employee.objects.filter(status=Employee.Status.ACTIVE)
            for emp in employees:
                if Payslip.objects.filter(employee=emp, period=period).exists():
                    continue
                basic = emp.base_salary
                allowances = (basic * Decimal("0.10")).quantize(Decimal("0.01"))
                deductions = Decimal("0.00")
                tax = (basic * tax_rate).quantize(Decimal("0.01"))
                slip = Payslip(
                    employee=emp, period=period,
                    basic=basic, allowances=allowances,
                    deductions=deductions, tax=tax,
                )
                slip.compute()
                slip.save()
                created += 1
        return Response({"detail": f"Generated {created} payslips."}, status=status.HTTP_201_CREATED)
