from flask import Blueprint, request, jsonify, flash, redirect, url_for
from flask_login import login_required, current_user
from app.models.models import Meeting, MeetingLog, User, Notification
from app import db
from datetime import datetime

meetings_bp = Blueprint('meetings', __name__, url_prefix='/api/meetings')

@meetings_bp.route('/create', methods=['POST'])
@login_required
def create_meeting():
    data = request.form
    try:
        new_meeting = Meeting(
            title=data.get('title'),
            participant_name=data.get('participant_name'),
            participant_role=data.get('participant_role'),
            email=data.get('email'),
            phone=data.get('phone'),
            purpose=data.get('purpose'),
            date_time=datetime.strptime(data.get('date_time'), '%Y-%m-%dT%H:%M'),
            location=data.get('location'),
            priority=data.get('priority', 'Medium'),
            notes=data.get('notes'),
            organizer_id=current_user.id
        )
        
        # Check if participant email corresponds to a registered user
        participant_user = User.query.filter_by(email=data.get('email')).first()
        if participant_user:
            new_meeting.participant_id = participant_user.id
            
        db.session.add(new_meeting)
        db.session.flush() # To get the meeting ID
        
        # Notify participant if they are a registered user
        if participant_user:
            notification = Notification(
                meeting_id=new_meeting.id,
                type='In-App',
                content=f"New meeting scheduled with you: {new_meeting.title} at {new_meeting.date_time}",
                status='Sent'
            )
            db.session.add(notification)
        
        log = MeetingLog(meeting_id=new_meeting.id, action="Meeting created by " + current_user.username)
        db.session.add(log)
        db.session.commit()
        
        flash('Meeting scheduled successfully!', 'success')
        return redirect(url_for('main.dashboard'))
    except Exception as e:
        db.session.rollback()
        flash(f'Error creating meeting: {str(e)}', 'danger')
        return redirect(url_for('main.dashboard'))

@meetings_bp.route('/<int:meeting_id>/status', methods=['POST'])
@login_required
def update_status(meeting_id):
    meeting = Meeting.query.get_or_404(meeting_id)
    if meeting.organizer_id != current_user.id and meeting.participant_id != current_user.id:
        return jsonify({'error': 'Unauthorized'}), 403
    
    status = request.json.get('status')
    meeting.status = status
    
    log = MeetingLog(meeting_id=meeting.id, action=f"Status updated to {status} by {current_user.username}")
    db.session.add(log)
    db.session.commit()
    
    return jsonify({'message': 'Status updated successfully'})

@meetings_bp.route('/list', methods=['GET'])
@login_required
def list_meetings():
    # Show meetings where user is either organizer or participant
    meetings = Meeting.query.filter(
        (Meeting.organizer_id == current_user.id) | 
        (Meeting.participant_id == current_user.id)
    ).all()
    return jsonify([{
        'id': m.id,
        'title': m.title,
        'start': m.date_time.isoformat(),
        'status': m.status,
        'priority': m.priority
    } for m in meetings])
