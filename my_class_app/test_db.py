from app import app
from extensions import db
from models import User

with app.app_context():
    db.create_all()
    if not User.query.filter_by(username='admin1').first():
        admin = User(username='admin1', password='adminpass', role='admin')
        student = User(username='student1', password='studentpass', role='student')
        db.session.add(admin)
        db.session.add(student)
        db.session.commit()
        print("Created users")
    else:
        print("Users already exist")
