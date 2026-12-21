from flask import Flask, render_template, redirect, url_for, request, flash
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from flask import request, redirect, url_for

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'  # SQLite database
app.config['SECRET_KEY'] = 'your_secret_key'  # Secret key for session management

db = SQLAlchemy(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'  # Redirects unauthorized users to login page

# User Model for Authentication
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
class Patient(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    birthday = db.Column(db.String(100), nullable=False)
    room_number = db.Column(db.String(10), nullable=False)
    diagnosis = db.Column(db.String(200), nullable=False)
    medication = db.Column(db.String(200), nullable=False)
    reports = db.Column(db.Text, nullable=True)
    notes = db.Column(db.Text)


# Create the database
with app.app_context():
    db.create_all()


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@app.route('/')
def home():
    return render_template('login.html')

# Route for Login Page
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')  # Use .get() to prevent errors
        password = request.form.get('password')

        print(f"DEBUG: Username entered: {username}") 
        print(f"DEBUG: Password entered: {password}")

        user = User.query.filter_by(username=username).first()

        if user and check_password_hash(user.password, password):
            login_user(user)
            return redirect(url_for('access'))  # Redirect to access page
        else:
            flash("Invalid username or password. Please try again.", "danger")
            return redirect(url_for('login'))

    return render_template('login.html')  
 

# Register Route
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        existing_user = User.query.filter_by(username=username).first()
        if existing_user:
            flash("Username already exists. Please choose another one.", "danger")
            return redirect(url_for('register'))

        hashed_password = generate_password_hash(password, method='pbkdf2:sha256')
        new_user = User(username=username, password=hashed_password)
        db.session.add(new_user)
        db.session.commit()
        return redirect(url_for('login'))

    return render_template('register.html')

# Route for acccess Page
@app.route('/access', methods=['GET', 'POST'])
@login_required
def access():
    if request.method == 'POST':
        access_code = request.form['access_code']
        correct_code = "1803336"  

        if access_code == correct_code:
            return redirect(url_for('dashboard'))
        else:
            flash("Invalid access code. Please try again.", "danger")

    return render_template('access.html')

# Route for Patient data
@app.route('/patients')
@login_required
def patients():
    patient_list = Patient.query.all()  # Fetch all patient records from the database
    return render_template('patients.html', patients=patient_list)

# Route for Dashboard
@app.route('/dashboard')
@login_required
def dashboard():
    patients = Patient.query.all()
    return render_template('dashboard.html', patients=patients)


# Route for Viewing a Patient Profille
@app.route('/view/<int:patient_id>')
@login_required
def view_patient(patient_id):
    patient = Patient.query.get_or_404(patient_id) #Fetches patient by ID
    return render_template('view.html', patient=patient)

# Route for Editing a Patient Profille
@app.route('/update/<int:patient_id>', methods=['GET', 'POST'])
def update_patient(patient_id):
    patient = Patient.query.get_or_404(patient_id)  # Fetch the patient details
    if request.method == 'POST':
        patient.notes = request.form['notes']
        db.session.commit()
        return redirect(url_for('update_patient', patient_id=patient.id))

    return render_template('update.html', patient=patient)
@app.route('/update_reports/<int:patient_id>', methods=['POST'])
def update_reports(patient_id):
    patient = Patient.query.get_or_404(patient_id)
    patient.reports = request.form['reports']
    db.session.commit()
    return redirect(url_for('view_patient', patient_id=patient.id))



@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))  # Redirect back to login page


# Runs the Flask app
if __name__ == '__main__':
    app.run(debug=True)


