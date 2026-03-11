from flask import Blueprint, render_template, redirect, url_for
from flask_login import login_required, current_user
from app.models.models import Meeting

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
    return redirect(url_for('auth.login'))

@main_bp.route('/dashboard')
@login_required
def dashboard():
    # Show meetings where user is either organizer or participant
    meetings = Meeting.query.filter(
        (Meeting.organizer_id == current_user.id) | 
        (Meeting.participant_id == current_user.id)
    ).order_by(Meeting.date_time.asc()).all()
    return render_template('dashboard.html', meetings=meetings)

@main_bp.route('/calendar')
@login_required
def calendar():
    return render_template('calendar.html')

@main_bp.route('/history')
@login_required
def history():
    # Show history for both roles
    meetings = Meeting.query.filter(
        (Meeting.organizer_id == current_user.id) | 
        (Meeting.participant_id == current_user.id)
    ).all()
    return render_template('history.html', meetings=meetings)

@main_bp.route('/notifications')
@login_required
def notifications():
    from app.models.models import Notification
    from sqlalchemy import desc
    notifs = Notification.query.order_by(desc(Notification.scheduled_time)).limit(50).all()
    return render_template('notification_center.html', notifications=notifs)

@main_bp.route('/profile')

@login_required
def profile():
    return render_template('profile.html')
