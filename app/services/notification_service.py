from app.models.models import Notification, MeetingLog
from app import db
from datetime import datetime

class NotificationService:
    @staticmethod
    def send_notification(meeting_id, type, content):
        """
        Simulates sending a notification (Email/SMS/WhatsApp)
        """
        notification = Notification(
            meeting_id=meeting_id,
            type=type,
            content=content,
            status='Sent', # In a real app, this would be 'Pending' and processed by a task queue
            scheduled_time=datetime.utcnow()
        )
        db.session.add(notification)
        
        log = MeetingLog(meeting_id=meeting_id, action=f"Notification sent: {type}")
        db.session.add(log)
        db.session.commit()
        
        print(f"[{type}] Sending notification for meeting {meeting_id}: {content}")
        return True

    @staticmethod
    def notify_status_change(meeting, new_status):
        templates = {
            'Confirmed': f"Hi {meeting.participant_name}, your meeting '{meeting.title}' is confirmed.",
            'Rescheduled': f"Hi {meeting.participant_name}, apologies, your meeting '{meeting.title}' has been rescheduled to {meeting.date_time}.",
            'Cancelled': f"Hi {meeting.participant_name}, your meeting '{meeting.title}' has been cancelled.",
        }
        content = templates.get(new_status, f"Meeting '{meeting.title}' status updated to {new_status}.")
        NotificationService.send_notification(meeting.id, 'Email', content)
