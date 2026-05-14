from decimal import Decimal

from rest_framework import serializers

from .models import Payslip, PayPeriod


class PayPeriodSerializer(serializers.ModelSerializer):
    class Meta:
        model = PayPeriod
        fields = ("id", "year", "month", "locked", "created_at")
        read_only_fields = ("id", "created_at")


class PayslipSerializer(serializers.ModelSerializer):
    employee_code = serializers.CharField(source="employee.employee_code", read_only=True)
    employee_name = serializers.CharField(source="employee.user.full_name", read_only=True)
    period_label = serializers.SerializerMethodField()

    class Meta:
        model = Payslip
        fields = ("id", "employee", "employee_code", "employee_name", "period",
                  "period_label", "basic", "allowances", "deductions", "tax",
                  "net_pay", "currency", "notes", "created_at")
        read_only_fields = ("id", "net_pay", "created_at",
                            "employee_code", "employee_name", "period_label")

    def get_period_label(self, obj) -> str:
        return f"{obj.period.year}-{obj.period.month:02d}"

    def create(self, validated):
        instance = Payslip(**validated)
        instance.compute()
        instance.save()
        return instance

    def update(self, instance, validated):
        for k, v in validated.items():
            setattr(instance, k, v)
        instance.compute()
        instance.save()
        return instance


class GeneratePayrollSerializer(serializers.Serializer):
    period = serializers.PrimaryKeyRelatedField(queryset=PayPeriod.objects.all())
    tax_rate = serializers.DecimalField(max_digits=5, decimal_places=4, default=Decimal("0.10"))
