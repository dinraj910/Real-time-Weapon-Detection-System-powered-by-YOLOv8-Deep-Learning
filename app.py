from flask import Flask, render_template, request, jsonify, send_from_directory
from ultralytics import YOLO
import cv2, os, base64
import numpy as np
from datetime import datetime

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = "uploads"
app.config["RESULTS_FOLDER"] = "static/results"

# Create results folder if it doesn't exist
os.makedirs(app.config["RESULTS_FOLDER"], exist_ok=True)

model = YOLO("model/best.pt")

# Print model info for debugging
print(f"Model classes: {model.names}")
print(f"Number of classes: {len(model.names)}")

def assess_threat(cls, conf):
    if conf >= 0.65:
        return "HIGH", "High confidence weapon detected. Immediate action required."
    elif conf >= 0.35:
        return "MEDIUM", "Possible weapon detected. Manual review recommended."
    else:
        return "LOW", "Low confidence detection. Monitoring only."

def detect_image(img, save_result=False):
    try:
        results = model(img, conf=0.25)[0]  # Lower threshold for better detection
        alerts = []
        result_path = None

        # Draw bounding boxes if requested
        if save_result:
            # Read image if it's a path
            if isinstance(img, str):
                image = cv2.imread(img)
            else:
                image = img.copy()
            
            # Draw boxes on image
            for box in results.boxes:
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                conf = float(box.conf[0])
                cls_id = int(box.cls[0])
                label = model.names[cls_id]
                
                # Choose color based on confidence
                if conf >= 0.7:
                    color = (0, 0, 255)  # Red for high confidence
                elif conf >= 0.4:
                    color = (0, 165, 255)  # Orange for medium
                else:
                    color = (0, 255, 255)  # Yellow for low
                
                # Draw rectangle
                cv2.rectangle(image, (x1, y1), (x2, y2), color, 3)
                
                # Draw label background
                label_text = f"{label} {conf:.2f}"
                (text_width, text_height), baseline = cv2.getTextSize(
                    label_text, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2
                )
                cv2.rectangle(
                    image, 
                    (x1, y1 - text_height - 10), 
                    (x1 + text_width, y1), 
                    color, 
                    -1
                )
                
                # Draw label text
                cv2.putText(
                    image, 
                    label_text, 
                    (x1, y1 - 5), 
                    cv2.FONT_HERSHEY_SIMPLEX, 
                    0.6, 
                    (255, 255, 255), 
                    2
                )
            
            # Save result image
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            result_filename = f"detection_{timestamp}.jpg"
            result_path = os.path.join(app.config["RESULTS_FOLDER"], result_filename)
            cv2.imwrite(result_path, image)
            # Normalize path for URL (use forward slashes)
            result_path = result_filename

        if len(results.boxes) == 0:
            alerts.append({
                "object": "None",
                "confidence": 0,
                "level": "SAFE",
                "message": "No threats detected in the image.",
                "result_image": result_path
            })
            return alerts

        for box in results.boxes:
            cls_id = int(box.cls[0])
            conf = float(box.conf[0])
            label = model.names[cls_id]
            level, msg = assess_threat(label, conf)

            alerts.append({
                "object": label,
                "confidence": round(conf, 2),
                "level": level,
                "message": msg,
                "result_image": result_path
            })

        return alerts
    except Exception as e:
        print(f"Detection error: {str(e)}")
        return [{"object": "Error", "confidence": 0, "level": "ERROR", "message": f"Detection failed: {str(e)}", "result_image": None}]

@app.route("/", methods=["GET", "POST"])
def index():
    alerts = None

    if request.method == "POST":
        try:
            if "image" not in request.files:
                alerts = [{"object": "Error", "confidence": 0, "level": "ERROR", "message": "No image file uploaded.", "result_image": None}]
            else:
                file = request.files["image"]
                if file.filename == "":
                    alerts = [{"object": "Error", "confidence": 0, "level": "ERROR", "message": "No file selected.", "result_image": None}]
                else:
                    path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
                    file.save(path)
                    alerts = detect_image(path, save_result=True)
        except Exception as e:
            print(f"Upload error: {str(e)}")
            alerts = [{"object": "Error", "confidence": 0, "level": "ERROR", "message": f"Upload failed: {str(e)}", "result_image": None}]

    return render_template("index.html", alerts=alerts)

@app.route("/webcam", methods=["POST"])
def webcam_detect():
    try:
        data = request.json["image"]
        img_bytes = base64.b64decode(data.split(",")[1])
        img = cv2.imdecode(np.frombuffer(img_bytes, np.uint8), cv2.IMREAD_COLOR)
        alerts = detect_image(img)
        return jsonify(alerts)
    except Exception as e:
        print(f"Webcam detection error: {str(e)}")
        return jsonify([{"object": "Error", "confidence": 0, "level": "ERROR", "message": f"Webcam detection failed: {str(e)}"}])

@app.route("/static/results/<filename>")
def serve_result(filename):
    return send_from_directory(app.config["RESULTS_FOLDER"], filename)

if __name__ == "__main__":
    os.makedirs("uploads", exist_ok=True)
    os.makedirs(app.config["RESULTS_FOLDER"], exist_ok=True)
    app.run(debug=True)
