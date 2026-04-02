from flask import Flask, request
import firebase_admin
from firebase_admin import credentials, firestore
from flask_cors import CORS

app = Flask(__name__)
CORS(app)   # 👈 ADD THIS

# Load Firebase key
cred = credentials.Certificate("firebase_key.json")
firebase_admin.initialize_app(cred)

db = firestore.client()

@app.route('/submit', methods=['POST'])
def submit():
    data = request.get_json()

    kuid = data["kuid"]
    password = data["password"]
    event = data["event"]

    # Store in Firestore
    db.collection("eventData").add({
        "kuid": kuid,
        "password": password,
        "event": event
    })

    return {"message": "Data saved successfully"}   # no jsonify → no warning

if __name__ == '__main__':
    app.run(debug=True)