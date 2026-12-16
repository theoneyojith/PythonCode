from django.db import models


class Employee(models.Model):
    DEPARTMENT_CHOICES = [
        ("ENG", "Engineering"),
        ("HR", "Human Resources"),
        ("FIN", "Finance"),
        ("SAL", "Sales"),
        ("MKT", "Marketing"),
        ("OPS", "Operations"),
    ]

    first_name = models.CharField(max_length=60)
    last_name = models.CharField(max_length=60)
    email = models.EmailField(unique=True)
    department = models.CharField(max_length=3, choices=DEPARTMENT_CHOICES)
    job_title = models.CharField(max_length=100)
    salary = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )
    date_joined = models.DateField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["last_name", "first_name"]

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}".strip()

    def __str__(self):
        return self.full_name