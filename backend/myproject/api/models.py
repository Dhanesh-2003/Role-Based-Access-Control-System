from django.db import models
from  django.contrib.auth. models import AbstractUser

# Create your models here.
class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ('manager','Manager'),
        ('admin','Admin'),
        ('customer','Customer'),
    )
    role = models.CharField(max_length=10 ,choices = ROLE_CHOICES, default='customer')