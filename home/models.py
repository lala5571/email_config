
from django.db import models
from django.core.validators import (
    validate_email,
    RegexValidator
)

class Student(models.Model):

    roll_no = models.PositiveIntegerField(unique=True)

    registration_number = models.CharField(
        max_length=20,
        unique=True
    )

    name = models.CharField(max_length=100)

    email = models.EmailField(
        unique=True,
        validators=[validate_email]
    )

    mobile_number = models.CharField(
        max_length=10,
        validators=[
            RegexValidator(
                regex=r'^[6-9]\d{9}$',
                message="Enter a valid 10-digit Indian mobile number."
            )
        ]
    )

    def __str__(self):
        return f"{self.roll_no} - {self.name}"
