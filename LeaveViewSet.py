from rest_framework.viewsets import ViewSet
from rest_framework.response import Response
from company_tracker.services.LeaveService import LeaveService

class LeaveViewSet(ViewSet):
    def list(self, request):
        user = request.user
        leaves = LeaveService.get_leaves(user)
        return Response([{
            "start_date": leave.start_date,
            "end_date": leave.end_date,
            "is_approved": leave.is_approved
        } for leave in leaves])
