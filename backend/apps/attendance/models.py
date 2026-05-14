from django.db import models

from apps.common.models import BaseModel
from apps.employees.models import Employee


class Attendance(BaseModel):
    class Status(models.TextChoices):
        PRESENT = "PRESENT", "Present"
        ABSENT = "ABSENT", "Absent"
        LATE = "LATE", "Late"
        HALF_DAY = "HALF_DAY", "Half day"

    employee = models.ForeignKey(Employee, related_name="attendances", on_delete=models.CASCADE)
    date = models.DateField()
    check_in = models.DateTimeField(null=True, blank=True)
    check_out = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.PRESENT)
    remarks = models.CharField(max_length=255, blank=True)

    class Meta(BaseModel.Meta):
        ordering = ("-date", "employee__employee_code")
        constraints = [
            models.UniqueConstraint(fields=("employee", "date"), name="uniq_attendance_employee_date"),
        ]
        indexes = [models.Index(fields=["date"])]

    @property
    def hours_worked(self) -> float:
        if self.check_in and self.check_out:
            return round((self.check_out - self.check_in).total_seconds() / 3600, 2)
        return 0.0
