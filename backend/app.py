from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import base64
import numpy as np
import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "*"}})

# --- DB CONFIG ---
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://postgres:root@localhost:5432/signcare_db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# =====================
# MODELS (MATCH PGADMIN)
# =====================

class Staff(db.Model):
    __tablename__ = 'staff'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    role = db.Column(db.String(20), default='staff', nullable=False)


class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    added_by_staff_id = db.Column(db.Integer, db.ForeignKey('staff.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class Session(db.Model):
    __tablename__ = 'sessions'
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    sign_practiced = db.Column(db.String(50))
    accuracy = db.Column(db.Float, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

# =====================
# MEDIAPIPE
# =====================

base_options = python.BaseOptions(model_asset_path='gesture_recognizer.task')
options = vision.GestureRecognizerOptions(base_options=base_options)
recognizer = vision.GestureRecognizer.create_from_options(options)

SIGN_DICTIONARY = {
    "ILoveYou": "I Love You",
    "Victory": "Victory / Peace",
    "Pointing_Up": "You / Point",
    "Closed_Fist": "Letter S / Fist",
    "Open_Palm": "Hi / Hello",
    "Thumb_Up": "Correct / Good",
    "Thumb_Down": "Bad",
    "Middle_Finger": "Offensive Gesture",
    "Help_Sign": "Help",
    "Me_Sign": "Me",
    "None": "Scanning..."
}

def recognize_sign(frame):
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
    result = recognizer.recognize(mp_image)

    if not result.gestures:
        return "None", 0, "No gesture detected"

    gesture = result.gestures[0][0]
    name = SIGN_DICTIONARY.get(gesture.category_name, gesture.category_name)
    return name, float(gesture.score) * 100, f"Detected: {name}"

# =====================
# AUTH ROUTES
# =====================

@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    email = data.get('email')
    password = data.get('password')

    staff = Staff.query.filter_by(email=email).first()
    if staff and check_password_hash(staff.password_hash, password):
        return jsonify({
            "user": {
                "id": staff.id,
                "name": staff.name,
                "email": staff.email,
                "role": staff.role
            }
        })

    user = User.query.filter_by(email=email).first()
    if user and check_password_hash(user.password_hash, password):
        return jsonify({
            "user": {
                "id": user.id,
                "name": user.name,
                "email": user.email,
                "role": "student"
            }
        })

    return jsonify({"message": "Invalid credentials"}), 401


@app.route('/api/register', methods=['POST'])
def register():
    data = request.json

    if User.query.filter_by(email=data['email']).first():
        return jsonify({"message": "Email already exists"}), 400

    user = User(
        name=data['name'],
        email=data['email'],
        password_hash=generate_password_hash(data['password']),
        added_by_staff_id=data.get('staff_id')
    )

    db.session.add(user)
    db.session.commit()
    return jsonify({"message": "Student created"}), 201

# =====================
# STAFF ROUTES
# =====================

@app.route('/api/users', methods=['GET'])
def get_users():
    users = User.query.all()
    return jsonify({
        "users": [
            {
                "id": u.id,
                "name": u.name,
                "email": u.email
            } for u in users
        ]
    })

# =====================
# SESSION / CAMERA
# =====================

@app.route('/api/detect-accuracy', methods=['POST'])
def detect_accuracy():
    data = request.json
    image_data = data.get('image')
    user_id = data.get('user_id')

    header, encoded = image_data.split(',', 1)
    frame = cv2.imdecode(
        np.frombuffer(base64.b64decode(encoded), np.uint8),
        cv2.IMREAD_COLOR
    )

    sign, accuracy, feedback = recognize_sign(frame)

    if user_id and accuracy > 50:
        session = Session(
            student_id=user_id,
            sign_practiced=sign,
            accuracy=accuracy
        )
        db.session.add(session)
        db.session.commit()

    return jsonify({
        "sign": sign,
        "accuracy": accuracy,
        "feedback": feedback
    })


@app.route('/api/sessions', methods=['GET'])
def get_sessions():
    user_id = request.args.get('user_id')

    if not user_id or not user_id.isdigit():
        return jsonify({"sessions": []}), 200

    sessions = Session.query.filter_by(
        student_id=int(user_id)
    ).order_by(Session.created_at.desc()).all()

    return jsonify({
        "sessions": [
            {
                "sign_practiced": s.sign_practiced,
                "accuracy": s.accuracy,
                "date": s.created_at.isoformat()
            } for s in sessions
        ]
    })


@app.route('/api/stats', methods=['GET'])
def get_stats():
    user_id = request.args.get('user_id', type=int)
    if not user_id:
        return jsonify({
            "total_lessons": 0,
            "completed_lessons": 0,
            "total_sessions": 0,
            "progress_percentage": 0
        })

    total_sessions = Session.query.filter_by(student_id=user_id).count()

    return jsonify({
        "total_lessons": 10,
        "completed_lessons": min(total_sessions, 10),
        "total_sessions": total_sessions,
        "progress_percentage": min(total_sessions * 10, 100)
    })


# =====================
# START APP
# =====================

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(host='0.0.0.0', port=5000, debug=True)
