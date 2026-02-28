from flask import Flask, request, jsonify, send_from_directory, session
from flask_cors import CORS
from database import db, Donor, Hospital, BloodRequest, init_db
import hashlib

app = Flask(__name__, static_folder='static')
app.secret_key = 'blood_donor_secret_key'
CORS(app)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///blood_donor.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

init_db(app)

# Helper function for hashing password
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# ==================== AUTH ROUTES ====================

# Donor Registration
@app.route('/api/donor/register', methods=['POST'])
def donor_register():
    data = request.get_json()
    if Donor.query.filter_by(phone=data['phone']).first():
        return jsonify({'success': False, 'message': 'Phone already registered'}), 400
    
    donor = Donor(
        name=data['name'],
        phone=data['phone'],
        email=data.get('email', ''),
        password=hash_password(data['password']),
        blood_group=data['blood_group'],
        location=data['location'],
        available=True,
        trust_score=50
    )
    db.session.add(donor)
    db.session.commit()
    return jsonify({'success': True, 'message': 'Registered successfully!', 'donor': donor.to_dict()})

# Donor Login
@app.route('/api/donor/login', methods=['POST'])
def donor_login():
    data = request.get_json()
    donor = Donor.query.filter_by(phone=data['phone']).first()
    
    if donor and donor.password == hash_password(data['password']):
        session['donor_id'] = donor.id
        session['donor_name'] = donor.name
        return jsonify({'success': True, 'message': 'Login successful!', 'donor': donor.to_dict()})
    
    return jsonify({'success': False, 'message': 'Invalid credentials'}), 401

# Hospital Registration
@app.route('/api/hospital/register', methods=['POST'])
def hospital_register():
    data = request.get_json()
    if Hospital.query.filter_by(email=data['email']).first():
        return jsonify({'success': False, 'message': 'Email already registered'}), 400
    
    hospital = Hospital(
        name=data['name'],
        email=data['email'],
        password=hash_password(data['password']),
        phone=data['phone'],
        address=data['address'],
        license_number=data['license_number'],
        verified=False
    )
    db.session.add(hospital)
    db.session.commit()
    return jsonify({'success': True, 'message': 'Registered successfully! Pending verification.'})

# Hospital Login
@app.route('/api/hospital/login', methods=['POST'])
def hospital_login():
    data = request.get_json()
    hospital = Hospital.query.filter_by(email=data['email']).first()
    
    if hospital and hospital.password == hash_password(data['password']):
        session['hospital_id'] = hospital.id
        session['hospital_name'] = hospital.name
        return jsonify({'success': True, 'message': 'Login successful!', 'hospital': hospital.to_dict()})
    
    return jsonify({'success': False, 'message': 'Invalid credentials'}), 401

# Logout
@app.route('/api/logout', methods=['POST'])
def logout():
    session.clear()
    return jsonify({'success': True, 'message': 'Logged out'})

# Get current user
@app.route('/api/current-user', methods=['GET'])
def current_user():
    if 'donor_id' in session:
        donor = Donor.query.get(session['donor_id'])
        return jsonify({'type': 'donor', 'user': donor.to_dict()})
    if 'hospital_id' in session:
        hospital = Hospital.query.get(session['hospital_id'])
        return jsonify({'type': 'hospital', 'user': hospital.to_dict()})
    return jsonify({'type': None})

# ==================== DATA ROUTES ====================

@app.route('/api/donors', methods=['GET'])
def get_donors():
    donors = Donor.query.filter_by(available=True).all()
    return jsonify({'success': True, 'donors': [d.to_dict() for d in donors]})

@app.route('/api/search', methods=['POST'])
def search():
    data = request.get_json()
    blood_group = data.get('blood_group', '').upper()
    location = data.get('location', '').lower()
    
    query = Donor.query.filter_by(available=True)
    if blood_group: query = query.filter(Donor.blood_group == blood_group)
    if location: query = query.filter(Donor.location.ilike(f'%{location}%'))
    
    donors = query.order_by(Donor.trust_score.desc()).all()
    return jsonify({'success': True, 'donors': [d.to_dict() for d in donors], 'count': len(donors)})

@app.route('/api/request', methods=['POST'])
def create_request():
    data = request.get_json()
    hospital_id = session.get('hospital_id')
    
    req = BloodRequest(
        patient_name=data['patient_name'],
        requester_phone=data['requester_phone'],
        blood_group=data['blood_group'],
        units=data.get('units', 1),
        hospital=data['hospital'],
        hospital_id=hospital_id,
        urgency=data.get('urgency', 'Standard'),
        status='Pending'
    )
    db.session.add(req)
    db.session.commit()
    
    matching = Donor.query.filter(Donor.blood_group == data['blood_group'], Donor.available == True).all()
    return jsonify({'success': True, 'request_id': req.id, 'matched': len(matching)})

@app.route('/api/requests', methods=['GET'])
def get_requests():
    reqs = BloodRequest.query.order_by(BloodRequest.created_at.desc()).all()
    return jsonify({'success': True, 'requests': [r.to_dict() for r in reqs]})

@app.route('/api/hospital/requests', methods=['GET'])
def hospital_requests():
    hospital_id = session.get('hospital_id')
    if not hospital_id:
        return jsonify({'success': False, 'message': 'Not logged in'}), 401
    
    reqs = BloodRequest.query.filter_by(hospital_id=hospital_id).order_by(BloodRequest.created_at.desc()).all()
    return jsonify({'success': True, 'requests': [r.to_dict() for r in reqs]})

@app.route('/api/accept', methods=['POST'])
def accept():
    data = request.get_json()
    blood_req = BloodRequest.query.get(data['request_id'])
    if blood_req:
        accepted = blood_req.accepted_donors.split(',') if blood_req.accepted_donors else []
        if str(data['donor_id']) not in accepted:
            accepted.append(str(data['donor_id']))
            blood_req.accepted_donors = ','.join(accepted)
            blood_req.status = 'Donor Found'
            db.session.commit()
            return jsonify({'success': True})
    return jsonify({'success': False})

@app.route('/api/donor/update-availability', methods=['POST'])
def update_availability():
    data = request.get_json()
    donor_id = session.get('donor_id')
    if donor_id:
        donor = Donor.query.get(donor_id)
        donor.available = data['available']
        db.session.commit()
        return jsonify({'success': True})
    return jsonify({'success': False}), 401

@app.route('/api/stats', methods=['GET'])
def stats():
    return jsonify({
        'success': True,
        'total': Donor.query.count(),
        'active': Donor.query.filter_by(available=True).count(),
        'requests': BloodRequest.query.count()
    })

# Serve static files
@app.route('/')
def index():
    return send_from_directory('static', 'index.html')

@app.route('/<path:path>')
def static_files(path):
    return send_from_directory('static', path)

if __name__ == '__main__':
    print("\n" + "="*50)
    print("🚀 Blood Donor App running at http://localhost:8000")
    print("="*50 + "\n")
    app.run(debug=True, port=8000)