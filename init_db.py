from app import db, create_app
from app.models.models import Role, User, SystemSettings

app = create_app()

def init_db():
    with app.app_context():
        # Create all tables
        db.create_all()
        
        # Add default roles if not exists
        roles = ['Admin', 'Manager', 'Employee']
        for role_name in roles:
            if not Role.query.filter_by(name=role_name).first():
                role = Role(name=role_name)
                db.session.add(role)
        
        # Add default admin user if not exists
        if not User.query.filter_by(username='admin').first():
            admin_role = Role.query.filter_by(name='Admin').first()
            admin = User(username='admin', email='admin@commitsync.com', role_id=admin_role.id)
            admin.set_password('admin123')
            db.session.add(admin)
            
        db.session.commit()
        print("Database initialized successfully.")

if __name__ == '__main__':
    init_db()
