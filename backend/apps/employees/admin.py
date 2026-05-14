from django.contrib import admin

from .models import Employee, EmployeeDocument


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ("employee_code", "user", "department", "designation", "status",
                    "date_of_joining", "base_salary")
    list_filter = ("department", "status", "gender")
    search_fields = ("employee_code", "user__email", "user__first_name", "user__last_name")
    autocomplete_fields = ("user", "department", "designation", "manager")


@admin.register(EmployeeDocument)
class EmployeeDocumentAdmin(admin.ModelAdmin):
    list_display = ("employee", "doc_type", "title", "created_at")
    list_filter = ("doc_type",)
