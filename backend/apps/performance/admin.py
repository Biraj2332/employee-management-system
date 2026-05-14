from django.contrib import admin

from .models import PerformanceReview


@admin.register(PerformanceReview)
class PerformanceReviewAdmin(admin.ModelAdmin):
    list_display = ("employee", "period_year", "cycle", "rating", "reviewer")
    list_filter = ("period_year", "cycle", "rating")
    search_fields = ("employee__employee_code",)
