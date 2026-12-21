import csv
from app import db, Patient, app  

# load patients from CSV into database
def load_patients_from_csv():
    with app.app_context():
        db.drop_all()  
        db.create_all()  # Recreate the database tables

        with open('patients.csv', newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                new_patient = Patient(
                    name=row['name'],
                    birthday=row['birthday'],
                    room_number=row['room_number'],
                    diagnosis=row['diagnosis'],
                    medication=row['medication'],
                    reports=row['reports'],
                    notes=row['notes']
                )
                db.session.add(new_patient)
        
        db.session.commit()
        print("Patient data successfully loaded.")

if __name__ == "__main__":
    load_patients_from_csv()
