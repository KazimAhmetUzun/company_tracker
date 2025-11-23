from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
  
    is_manager = models.BooleanField(default=False)  
    annual_leave_days = models.PositiveIntegerField(default=15)  

    def deduct_leave(self, days: int):
        
        if days <= self.annual_leave_days:
            self.annual_leave_days -= days
            self.save()
        else:
            raise ValueError("Insufficient leave days")
