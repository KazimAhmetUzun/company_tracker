from django.db import models
from datetime import datetime, time

class Attendance(models.Model):
    
    user = models.ForeignKey('User', on_delete=models.CASCADE)
    check_in = models.DateTimeField(null=True, blank=True)
    check_out = models.DateTimeField(null=True, blank=True)
    date = models.DateField(auto_now_add=True)

    def calculate_lateness(self):
        
        company_start_time = time(8, 0)  # 08:00 AM
        if self.check_in:
            lateness = datetime.combine(self.date, self.check_in.time()) - datetime.combine(self.date, company_start_time)
            return max(0, lateness.total_seconds() // 60)
        return 0

    def __str__(self):
        return f"{self.user.username} - {self.date}"
