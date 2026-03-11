from flask import Blueprint, render_template, abort
from flask_login import login_required, current_user
from app.models.models import User, Meeting, Role

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

@admin_bp.before_request
@login_required
def check_admin():
    if current_user.role.name != 'Admin':
        abort(403)

@admin_bp.route('/dashboard')
def dashboard():
    users_count = User.query.count()
    meetings_count = Meeting.query.count()
    recent_meetings = Meeting.query.order_by(Meeting.date_time.desc()).limit(10).all()
    return render_template('admin_dashboard.html', 
                         users_count=users_count, 
                         meetings_count=meetings_count,
                         recent_meetings=recent_meetings)

@admin_bp.route('/users')
def manage_users():
    users = User.query.all()
    return render_template('admin_users.html', users=users)
