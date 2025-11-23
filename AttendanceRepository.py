

from company_tracker.models.Attendance import Attendance


class AttendanceRepository:
    @staticmethod
    def get_user_attendance(user):
        return Attendance.objects.filter(user=user)
