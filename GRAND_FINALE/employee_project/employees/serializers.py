from rest_framework import serializers

from .models import Employee


class EmployeeSerializer(serializers.ModelSerializer):
    full_name = serializers.CharField(read_only=True)
    department_display = serializers.CharField(
        source="get_department_display", read_only=True
    )

    class Meta:
        model = Employee
        fields = [
            "id", "first_name", "last_name", "full_name", "email",
            "department", "department_display", "job_title", "salary",
            "date_joined", "is_active", "created_at", "updated_at",
        ]
        read_only_fields = ["created_at", "updated_at"]

    def validate_salary(self, value):
        if value < 0:
            raise serializers.ValidationError("Salary can't be negative.")
        return value

    def validate_email(self, value):
        value = value.lower()
        qs = Employee.objects.filter(email__iexact=value)
        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise serializers.ValidationError("An employee with this email already exists.")
        return value
