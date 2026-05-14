from django.conf import settings
from django.db import models

from apps.common.models import BaseModel
from apps.employees.models import Employee


class LeaveType(BaseModel):
    name = models.CharField(max_length=80, unique=True)
    days_per_year = models.PositiveSmallIntegerField(default=0)
    paid = models.BooleanField(default=True)

    class Meta(BaseModel.Meta):
        ordering = ("name",)

    def __str__(self) -> str:
        return self.name


class LeaveRequest(BaseModel):
    class Status(models.TextChoices):
        PENDING = "PENDING", "Pending"
        APPROVED = "APPROVED", "Approved"
        REJECTED = "REJECTED", "Rejected"
        CANCELLED = "CANCELLED", "Cancelled"

    employee = models.ForeignKey(Employee, related_name="leave_requests", on_delete=models.CASCADE)
    leave_type = models.ForeignKey(LeaveType, related_name="requests", on_delete=models.PROTECT)
    start_date = models.DateField()
    end_date = models.DateField()
    reason = models.TextField(blank=True)
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.PENDING)
    decided_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, null=True, blank=True,
        related_name="leaves_decided", on_delete=models.SET_NULL,
    )
    decided_at = models.DateTimeField(null=True, blank=True)
    decision_note = models.CharField(max_length=255, blank=True)

    class Meta(BaseModel.Meta):
        ordering = ("-start_date",)

    @property
    def days(self) -> int:
        return (self.end_date - self.start_date).days + 1
