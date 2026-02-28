from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Donor(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(20), unique=True, nullable=False)
    email = db.Column(db.String(100), nullable=True)
    password = db.Column(db.String(200), nullable=False, default='password123')
    blood_group = db.Column(db.String(5), nullable=False)
    location = db.Column(db.String(100), nullable=False)
    latitude = db.Column(db.Float, nullable=True)
    longitude = db.Column(db.Float, nullable=True)
    available = db.Column(db.Boolean, default=True)
    trust_score = db.Column(db.Integer, default=50)
    total_donations = db.Column(db.Integer, default=0)
    last_donation_date = db.Column(db.Date, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'phone': self.phone,
            'email': self.email,
            'blood_group': self.blood_group,
            'location': self.location,
            'available': self.available,
            'trust_score': self.trust_score,
            'total_donations': self.total_donations
        }

class Hospital(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    address = db.Column(db.String(300), nullable=False)
    license_number = db.Column(db.String(100), unique=True, nullable=False)
    verified = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'phone': self.phone,
            'address': self.address,
            'verified': self.verified
        }

class BloodRequest(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    patient_name = db.Column(db.String(100), nullable=False)
    requester_phone = db.Column(db.String(20), nullable=False)
    blood_group = db.Column(db.String(5), nullable=False)
    units = db.Column(db.Integer, default=1)
    hospital = db.Column(db.String(200), nullable=False)
    hospital_id = db.Column(db.Integer, nullable=True)
    urgency = db.Column(db.String(20), default='Standard')
    status = db.Column(db.String(20), default='Pending')
    latitude = db.Column(db.Float, nullable=True)
    longitude = db.Column(db.Float, nullable=True)
    accepted_donors = db.Column(db.Text, default='')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'patient_name': self.patient_name,
            'requester_phone': self.requester_phone,
            'blood_group': self.blood_group,
            'units': self.units,
            'hospital': self.hospital,
            'urgency': self.urgency,
            'status': self.status,
            'accepted_donors': self.accepted_donors.split(',') if self.accepted_donors else [],
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S')
        }

def init_db(app):
    db.init_app(app)
    with app.app_context():
        # Drop and recreate all tables
        db.drop_all()
        db.create_all()
        seed_database()

def seed_database():
    # Sample donors
    donors = [
        Donor(name="John Doe", phone="9876543210", password="password123", blood_group="O+", location="New York", trust_score=85, total_donations=5, available=True),
        Donor(name="Jane Smith", phone="9876543211", password="password123", blood_group="A+", location="New York", trust_score=90, total_donations=8, available=True),
        Donor(name="Sarah Williams", phone="9876543213", password="password123", blood_group="O-", location="New York", trust_score=95, total_donations=12, available=True),
        Donor(name="Mike Johnson", phone="9876543212", password="password123", blood_group="B+", location="Brooklyn", trust_score=70, total_donations=3, available=True),
    ]
    db.session.add_all(donors)
    
    # Sample hospital
    hospital = Hospital(
        name="City General Hospital", 
        email="hospital@city.com", 
        password="password123",
        phone="1234567890",
        address="123 Main Street, New York",
        license_number="HOSP001",
        verified=True
    )
    db.session.add(hospital)
    db.session.commit()
    print("✅ Sample data added!")