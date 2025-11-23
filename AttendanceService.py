
from company_tracker.repositories.AttendanceRepository import AttendanceRepository


class AttendanceService:
    @staticmethod
    def calculate_and_apply_lateness(attendance):
        lateness = attendance.calculate_lateness()
        if lateness > 0:
            attendance.user.deduct_leave(lateness // 60)
        return lateness

    @staticmethod
    def get_attendance(user):
        return AttendanceRepository.get_attendance_by_user(user)
