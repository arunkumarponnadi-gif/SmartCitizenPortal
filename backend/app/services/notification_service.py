from app.models.notification import Notification
from app.extensions import db

class NotificationService:
    @staticmethod
    def send_notification(user_id: str, message: str):
        notification = Notification(
            user_id=user_id,
            message=message
        )
        db.session.add(notification)
        db.session.commit()
        
        # Here we could also integrate WebSocket emission or Email sending.
        return notification

notification_service = NotificationService()
