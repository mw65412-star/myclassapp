from flask import Flask, render_template, request, redirect, url_for, session
from extensions import db
from datetime import datetime
from models import User, Faculty

app = Flask(__name__)
app.secret_key = "secret_key_here"
app.config['SQLALCHEMY_DATABASE_URI'] = "mysql+pymysql://root:@localhost/myclassapp"
db.init_app(app)

@app.route('/')
def login():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def do_login():
    username = request.form['username']
    password = request.form['password']

    user = User.query.filter_by(username=username, password=password).first()

    if user:
        session['user_id'] = user.id
        session['role'] = user.role
        return redirect(url_for('index'))
    else:
        return "Invalid credentials. Try again."

@app.route('/index')
def index():
    if 'role' not in session:
        return redirect(url_for('login'))
    return render_template('index.html', role=session['role'])

@app.route('/faculty')
def faculty_page():
    faculties = Faculty.query.all()
    return render_template('faculty.html', faculties=faculties)

@app.route('/faculty/<int:faculty_id>/toggle')
def toggle_faculty(faculty_id):
    faculty = Faculty.query.get(faculty_id)

    if faculty.status == 'left':
        # Set all others to 'left'
        Faculty.query.update({Faculty.status: 'left'}, synchronize_session=False)
        db.session.commit()

        # Mark this one as 'arrived'
        faculty.status = 'arrived'
        faculty.timestamp = datetime.utcnow()
    else:
        faculty.status = 'left'
        faculty.timestamp = datetime.utcnow()

    db.session.commit()
    return redirect(url_for('faculty_page'))

if __name__ == "__main__":
    app.run(debug=True)
@app.route('/news')
def news_page():
    return "<h1>News Page Coming Soon</h1>"

