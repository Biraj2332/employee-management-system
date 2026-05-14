from django.db import models

from apps.common.models import BaseModel


class Department(BaseModel):
    name = models.CharField(max_length=120, unique=True)
    code = models.CharField(max_length=16, unique=True)
    description = models.TextField(blank=True)

    class Meta(BaseModel.Meta):
        ordering = ("name",)

    def __str__(self) -> str:
        return self.name


class Designation(BaseModel):
    title = models.CharField(max_length=120)
    department = models.ForeignKey(
        Department, related_name="designations", on_delete=models.CASCADE
    )
    level = models.PositiveSmallIntegerField(default=1)

    class Meta(BaseModel.Meta):
        ordering = ("department__name", "level", "title")
        constraints = [
            models.UniqueConstraint(
                fields=("department", "title"), name="uniq_designation_per_department"
            )
        ]

    def __str__(self) -> str:
        return f"{self.title} ({self.department.code})"
