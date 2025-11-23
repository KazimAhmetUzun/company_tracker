from company_tracker.models.Leave import Leave


class LeaveRepository:
    @staticmethod
    def get_user_leaves(user):
        return Leave.objects.filter(user=user)
