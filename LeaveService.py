

from company_tracker.repositories.LeaveRepository import LeaveRepository


class LeaveService:
    @staticmethod
    def approve_leave(leave):
        leave.is_approved = True
        leave.user.deduct_leave(leave.duration())
        leave.save()

    @staticmethod
    def reject_leave(leave):
        leave.is_approved = False
        leave.save()

    @staticmethod
    def get_leaves(user):
        return LeaveRepository.get_user_leaves(user)
