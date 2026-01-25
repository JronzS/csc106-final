from flask import Flask, request, jsonify
from flask_cors import CORS
import base64
import numpy as np
import cv2
import time
from datetime import datetime
from detector import SignDetector

app = Flask(__name__)
# Allow CORS for your Vue app running on localhost
CORS(app, resources={r"/api/*": {"origins": "*"}})

# Initialize Detector
# Ensure 'best.pt' exists in your 'runs/detect/train2/weights/' folder
# or change this path to your model location.
MODEL_PATH = "runs/detect/train2/weights/best.pt" 
detector = SignDetector(model_path=MODEL_PATH)

# --- Mock Database (In-Memory) ---
# In a real app, use SQLite or PostgreSQL
db = {
    "user": {"name": "Student", "email": "student@example.com"},
    "stats": {
        "total_lessons": 20,
        "completed_lessons": 3,
        "total_sessions": 0,
        "progress_percentage": 15
    },
    "sessions": [],
    "messages": [
        {"from": "tutor", "text": "Hello! I'm Tutor Maria. Ready to practice?", "time": "10:00 AM"}
    ]
}

# --- Auth Routes ---
@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    # Simulating successful login
    return jsonify({
        "token": "mock-token-123",
        "user": db["user"]
    })

# --- Detection Route ---
@app.route('/api/detect-sign', methods=['POST'])
def detect_sign():
    try:
        data = request.json
        image_data = data.get('image')
        if not image_data:
            return jsonify({"error": "No image"}), 400

        # Decode Base64
        header, encoded = image_data.split(",", 1)
        nparr = np.frombuffer(base64.b64decode(encoded), np.uint8)
        frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

        # Predict
        result = detector.predict(frame)
        return jsonify({"detection": result})
    except Exception as e:
        print(f"Detection Error: {e}")
        return jsonify({"error": str(e)}), 500

# --- Dashboard & Stats Routes ---
@app.route('/api/stats', methods=['GET'])
def get_stats():
    # Recalculate stats based on sessions
    db["stats"]["total_sessions"] = len(db["sessions"])
    return jsonify(db["stats"])

@app.route('/api/sessions', methods=['GET'])
def get_sessions():
    # Return most recent first
    return jsonify({"sessions": db["sessions"][::-1]})

@app.route('/api/save-session', methods=['POST'])
def save_session():
    data = request.json
    new_session = {
        "id": len(db["sessions"]) + 1,
        "date": datetime.now().isoformat(),
        "time": datetime.now().strftime("%I:%M %p"),
        "sign_practiced": data.get("sign_practiced", "Free Practice"),
        "accuracy": data.get("accuracy", 0),
        "duration": data.get("duration", 0),
        "status": "completed"
    }
    db["sessions"].append(new_session)
    
    # Update stats slightly
    db["stats"]["total_sessions"] += 1
    db["stats"]["progress_percentage"] = min(100, db["stats"]["progress_percentage"] + 1)
    
    return jsonify({"message": "Session saved", "session": new_session})

# --- Chat Routes ---
@app.route('/api/messages', methods=['GET'])
def get_messages():
    return jsonify({"messages": db["messages"]})

@app.route('/api/messages', methods=['POST'])
def send_message():
    data = request.json
    msg = {
        "from": data.get("from", "me"),
        "text": data.get("text"),
        "time": datetime.now().strftime("%I:%M %p")
    }
    db["messages"].append(msg)
    return jsonify(msg)

# --- Lessons Route ---
@app.route('/api/lessons', methods=['GET'])
def get_lessons():
    # Mock lessons data
    return jsonify({
        "lessons": [
            {"id": 1, "title": "Alphabet A-E", "category": "Basic Alphabet", "completed": True, "score": 100, "description": "Learn the first 5 letters", "order": 1},
            {"id": 2, "title": "Alphabet F-J", "category": "Basic Alphabet", "completed": False, "score": 0, "description": "Learn the next 5 letters", "order": 2},
            {"id": 3, "title": "Greetings", "category": "Common Phrases", "completed": False, "score": 0, "description": "Hello, Goodbye, Thank You", "order": 1},
        ]
    })

if __name__ == '__main__':
    print("🚀 Server running on http://localhost:5000")
    app.run(host='0.0.0.0', port=5000, debug=True)