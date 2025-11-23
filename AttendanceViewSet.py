from company_tracker.services.AttendanceService import AttendanceService
from rest_framework.viewsets import ViewSet
from rest_framework.response import Response

class AttendanceViewSet(ViewSet):
    def list(self, request):
        user = request.user
        attendance = AttendanceService.get_attendance(user)
        return Response([{
            "date": record.date,
            "check_in": record.check_in,
            "check_out": record.check_out
        } for record in attendance])
