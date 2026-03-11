from datetime import datetime, timedelta
from app.models.models import Meeting, RescheduleHistory, MeetingLog
from app import db
from app.services.notification_service import NotificationService

class ReschedulingEngine:
    @staticmethod
    def suggest_next_slot(meeting):
        """
        Simple logic to suggest the next slot: 1 day later at the same time
        """
        return meeting.date_time + timedelta(days=1)

    @staticmethod
    def reschedule_meeting(meeting_id, new_time, reason="Organizer unavailable"):
        meeting = Meeting.query.get(meeting_id)
        if not meeting:
            return False
            
        old_time = meeting.date_time
        meeting.date_time = new_time
        meeting.status = 'Rescheduled'
        
        history = RescheduleHistory(
            meeting_id=meeting.id,
            old_time=old_time,
            new_time=new_time,
            reason=reason
        )
        db.session.add(history)
        
        log = MeetingLog(meeting_id=meeting.id, action=f"Rescheduled to {new_time}")
        db.session.add(log)
        
        db.session.commit()
        
        # Notify participant
        NotificationService.notify_status_change(meeting, 'Rescheduled')
        return True
