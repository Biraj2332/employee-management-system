from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

from apps.common.models import BaseModel
from apps.employees.models import Employee


class PerformanceReview(BaseModel):
    class Cycle(models.TextChoices):
        Q1 = "Q1", "Quarter 1"
        Q2 = "Q2", "Quarter 2"
        Q3 = "Q3", "Quarter 3"
        Q4 = "Q4", "Quarter 4"
        ANNUAL = "ANNUAL", "Annual"

    employee = models.ForeignKey(Employee, related_name="reviews", on_delete=models.CASCADE)
    reviewer = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="reviews_given", on_delete=models.PROTECT
    )
    period_year = models.PositiveSmallIntegerField()
    cycle = models.CharField(max_length=8, choices=Cycle.choices)

    rating = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    strengths = models.TextField(blank=True)
    improvements = models.TextField(blank=True)
    goals = models.TextField(blank=True)
    comments = models.TextField(blank=True)

    class Meta(BaseModel.Meta):
        ordering = ("-period_year", "cycle")
        constraints = [
            models.UniqueConstraint(
                fields=("employee", "period_year", "cycle"),
                name="uniq_review_per_cycle",
            )
        ]
