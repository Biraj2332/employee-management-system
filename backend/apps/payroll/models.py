from django.db import models

from apps.common.models import BaseModel
from apps.employees.models import Employee


class PayPeriod(BaseModel):
    """A monthly pay period (e.g., May 2026)."""

    year = models.PositiveSmallIntegerField()
    month = models.PositiveSmallIntegerField()
    locked = models.BooleanField(default=False)

    class Meta(BaseModel.Meta):
        ordering = ("-year", "-month")
        constraints = [
            models.UniqueConstraint(fields=("year", "month"), name="uniq_pay_period"),
        ]

    def __str__(self) -> str:
        return f"{self.year}-{self.month:02d}"


class Payslip(BaseModel):
    employee = models.ForeignKey(Employee, related_name="payslips", on_delete=models.CASCADE)
    period = models.ForeignKey(PayPeriod, related_name="payslips", on_delete=models.CASCADE)

    basic = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    allowances = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    deductions = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    tax = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    net_pay = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    currency = models.CharField(max_length=3, default="NPR")
    notes = models.CharField(max_length=255, blank=True)

    class Meta(BaseModel.Meta):
        ordering = ("-period__year", "-period__month")
        constraints = [
            models.UniqueConstraint(fields=("employee", "period"), name="uniq_payslip"),
        ]

    def compute(self) -> None:
        self.net_pay = self.basic + self.allowances - self.deductions - self.tax
