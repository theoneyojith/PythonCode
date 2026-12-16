from django.contrib import admin

from .models import Employee


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ("full_name", "email", "department", "job_title", "salary", "is_active")
    list_filter = ("department", "is_active")
    search_fields = ("first_name", "last_name", "email", "job_title")
    date_hierarchy = "date_joined"
