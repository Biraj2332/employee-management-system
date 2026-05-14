from django.contrib import admin

from .models import PayPeriod, Payslip


@admin.register(PayPeriod)
class PayPeriodAdmin(admin.ModelAdmin):
    list_display = ("year", "month", "locked")
    list_filter = ("year", "locked")


@admin.register(Payslip)
class PayslipAdmin(admin.ModelAdmin):
    list_display = ("employee", "period", "basic", "net_pay", "currency")
    list_filter = ("period",)
    search_fields = ("employee__employee_code",)
