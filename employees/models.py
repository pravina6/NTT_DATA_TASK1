from django.db import models

class Employee(models.Model):
    # Unique Employee ID like EMP001
    emp_id = models.CharField(max_length=10, unique=True)
    # Employee full name
    name = models.CharField(max_length=100)
    # Department name (IT/HR/Finance)
    department = models.CharField(max_length=50)
    # Job role (can be auto-suggested by AI)
    role = models.CharField(max_length=100, blank=True)
    # Years of experience (number)
    experience_years = models.PositiveIntegerField()
    # Skills entered by user (used for AI role suggestion)
    skills = models.TextField()
    # Email of employee
    email = models.EmailField(unique=True)

    def __str__(self):
         # Display name in admin panel
        return f"{self.emp_id} - {self.name}"

