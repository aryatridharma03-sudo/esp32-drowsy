from flask import Flask, request, jsonify
import cv2
import numpy as np

app = Flask(__name__)

def detect_drowsy(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    brightness = np.mean(gray)

    if brightness < 70:
        return True
    return False

@app.route('/')
def home():
    return "ESP32 Drowsy AI Online"

@app.route('/check', methods=['POST'])
def check():

    if 'image' not in request.files:
        return jsonify({"status":"ERROR"})

    file = request.files['image']

    img = np.frombuffer(file.read(), np.uint8)
    img = cv2.imdecode(img, cv2.IMREAD_COLOR)

    if img is None:
        return jsonify({"status":"ERROR"})

    if detect_drowsy(img):
        return jsonify({"status":"DROWSY"})

    return jsonify({"status":"NORMAL"})

if __name__ == "__main__":
    app.run()
