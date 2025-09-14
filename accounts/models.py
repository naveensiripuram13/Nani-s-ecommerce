from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    GENDER_MALE = 'male'
    GENDER_FEMALE = 'female'
    GENDER_CHOICES = [
        (GENDER_MALE, 'Male'),
        (GENDER_FEMALE, 'Female'),
    ]

    mobile_number = models.CharField(max_length=15, blank=True)
    gender = models.CharField(max_length=6, choices=GENDER_CHOICES, blank=True)
    address = models.TextField(blank=True)

    def __str__(self) -> str:
        return self.username

# Create your models here.
