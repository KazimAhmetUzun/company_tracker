from celery import shared_task
from company_tracker.models.User import User

@shared_task
def notify_manager(manager_id, message):
    
    manager = User.objects.get(id=manager_id)
    
    print(f"Notification sent to {manager.username}: {message}")
