from datetime import datetime
from app import db, login_manager, bcrypt
from flask_login import UserMixin

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

class Role(db.Model):
    __tablename__ = 'roles'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True, nullable=False)
    users = db.relationship('User', backref='role', lazy=True)

    def __repr__(self):
        return f"Role('{self.name}')"

class User(db.Model, UserMixin):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    role_id = db.Column(db.Integer, db.ForeignKey('roles.id'), nullable=False)
    
    # Relationships
    organized_meetings = db.relationship('Meeting', backref='organizer', lazy=True, foreign_keys='Meeting.organizer_id')
    attended_meetings = db.relationship('Meeting', backref='participant', lazy=True, foreign_keys='Meeting.participant_id')

    def set_password(self, password):
        self.password_hash = bcrypt.generate_password_hash(password).decode('utf-8')

    def check_password(self, password):
        return bcrypt.check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f"User('{self.username}', '{self.email}')"

class Meeting(db.Model):
    __tablename__ = 'meetings'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    participant_name = db.Column(db.String(100), nullable=False)
    participant_role = db.Column(db.String(100))
    email = db.Column(db.String(120), nullable=False)
    phone = db.Column(db.String(20))
    purpose = db.Column(db.Text)
    date_time = db.Column(db.DateTime, nullable=False, index=True)
    location = db.Column(db.String(200))
    priority = db.Column(db.String(20), default='Medium') # Low, Medium, High
    status = db.Column(db.String(20), default='Scheduled') # Scheduled, Confirmed, Completed, Missed, Rescheduled, Cancelled
    notes = db.Column(db.Text)
    organizer_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    participant_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    
    logs = db.relationship('MeetingLog', backref='meeting', lazy=True)
    reschedules = db.relationship('RescheduleHistory', backref='meeting', lazy=True)
    notifications = db.relationship('Notification', backref='meeting', lazy=True)

    def __repr__(self):
        return f"Meeting('{self.title}', '{self.date_time}', '{self.status}')"

class Notification(db.Model):
    __tablename__ = 'notifications'
    id = db.Column(db.Integer, primary_key=True)
    meeting_id = db.Column(db.Integer, db.ForeignKey('meetings.id'), nullable=False)
    type = db.Column(db.String(20), nullable=False) # Email, SMS, WhatsApp
    content = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(20), default='Pending') # Pending, Sent, Failed
    scheduled_time = db.Column(db.DateTime, default=datetime.utcnow)

class MeetingLog(db.Model):
    __tablename__ = 'meeting_logs'
    id = db.Column(db.Integer, primary_key=True)
    meeting_id = db.Column(db.Integer, db.ForeignKey('meetings.id'), nullable=False)
    action = db.Column(db.String(200), nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

class RescheduleHistory(db.Model):
    __tablename__ = 'reschedule_history'
    id = db.Column(db.Integer, primary_key=True)
    meeting_id = db.Column(db.Integer, db.ForeignKey('meetings.id'), nullable=False)
    old_time = db.Column(db.DateTime, nullable=False)
    new_time = db.Column(db.DateTime, nullable=False)
    reason = db.Column(db.String(200))
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

class SystemSettings(db.Model):
    __tablename__ = 'system_settings'
    id = db.Column(db.Integer, primary_key=True)
    key = db.Column(db.String(50), unique=True, nullable=False)
    value = db.Column(db.Text, nullable=False)
