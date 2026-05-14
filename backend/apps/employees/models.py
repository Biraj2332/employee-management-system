from django.conf import settings
from django.db import models

from apps.common.models import BaseModel
from apps.departments.models import Department, Designation


class Employee(BaseModel):
    class Gender(models.TextChoices):
        MALE = "MALE", "Male"
        FEMALE = "FEMALE", "Female"
        OTHER = "OTHER", "Other"

    class Status(models.TextChoices):
        ACTIVE = "ACTIVE", "Active"
        ON_LEAVE = "ON_LEAVE", "On leave"
        TERMINATED = "TERMINATED", "Terminated"

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="employee",
    )
    employee_code = models.CharField(max_length=20, unique=True, db_index=True)
    department = models.ForeignKey(
        Department, related_name="employees", on_delete=models.PROTECT
    )
    designation = models.ForeignKey(
        Designation, related_name="employees", on_delete=models.PROTECT
    )
    manager = models.ForeignKey(
        "self", null=True, blank=True, related_name="reports", on_delete=models.SET_NULL
    )

    phone = models.CharField(max_length=20, blank=True)
    gender = models.CharField(max_length=10, choices=Gender.choices, blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    date_of_joining = models.DateField()
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.ACTIVE)

    address = models.CharField(max_length=255, blank=True)
    city = models.CharField(max_length=80, blank=True, default="Kathmandu")
    country = models.CharField(max_length=80, blank=True, default="Nepal")

    base_salary = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    avatar = models.ImageField(upload_to="avatars/", null=True, blank=True)

    class Meta(BaseModel.Meta):
        ordering = ("employee_code",)
        indexes = [
            models.Index(fields=["status"]),
            models.Index(fields=["department"]),
        ]

    def __str__(self) -> str:
        return f"{self.employee_code} - {self.user.full_name}"


class EmployeeDocument(BaseModel):
    class DocType(models.TextChoices):
        CONTRACT = "CONTRACT", "Contract"
        ID_PROOF = "ID_PROOF", "ID proof"
        CERTIFICATE = "CERTIFICATE", "Certificate"
        OTHER = "OTHER", "Other"

    employee = models.ForeignKey(
        Employee, related_name="documents", on_delete=models.CASCADE
    )
    doc_type = models.CharField(max_length=16, choices=DocType.choices)
    title = models.CharField(max_length=120)
    file = models.FileField(upload_to="employee_documents/")

    class Meta(BaseModel.Meta):
        ordering = ("-created_at",)
