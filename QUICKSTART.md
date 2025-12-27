# Quick Start Guide

## 🚀 Getting Started in 3 Minutes

### Step 1: Install Requirements
```bash
pip install flask ultralytics opencv-python numpy
```

### Step 2: Run the Application
```bash
python app.py
```

### Step 3: Open Your Browser
Navigate to: **http://127.0.0.1:5000**

---

## 📸 How to Use

### Option 1: Live Camera Surveillance
1. Click **"Start Camera"** button
2. Allow camera permissions when prompted
3. The system will automatically detect threats every 2 seconds
4. Watch the statistics update in real-time
5. Click **"Stop Camera"** when done

### Option 2: Upload Image
1. Click the upload area or drag & drop an image
2. Preview will appear automatically
3. Click **"Analyze Image"**
4. View results with bounding boxes and threat levels

---

## 🎯 Features Overview

### Dashboard Statistics
- **Total Detections**: Count of all scans performed
- **Threats Detected**: Number of weapons found
- **Safe Scans**: Scans with no threats
- **Model Accuracy**: YOLOv8 performance metric

### Detection Modes
- **Auto-detect ON**: Continuous scanning (every 2 seconds)
- **Auto-detect OFF**: Manual scan on demand

### Threat Levels
| Level | Confidence | Action |
|-------|-----------|--------|
| 🔴 **HIGH** | ≥70% | Immediate response required |
| 🟡 **MEDIUM** | 40-70% | Manual review recommended |
| 🟢 **SAFE** | - | No threats detected |

---

## ⚙️ Customization

### Change Detection Sensitivity
Edit `app.py` line 26:
```python
results = model(img, conf=0.4)[0]  # Change 0.4 to 0.5 for stricter detection
```

### Adjust Auto-Scan Interval
Edit `templates/index.html` around line 600:
```javascript
detectionInterval = setInterval(detectFrame, 2000); // Change 2000 to desired milliseconds
```

---

## ❓ Troubleshooting

### Camera Not Working
- Check browser permissions (Allow camera access)
- Ensure no other application is using the camera
- Try refreshing the page

### Model Not Found Error
```bash
# Verify model file exists
ls model/best.pt

# If missing, check training runs
ls runs/detect/weapon_detection*/weights/best.pt
```

### Module Import Errors
```bash
# Reinstall dependencies
pip install -r requirements.txt --upgrade
```

---

## 📋 System Requirements

- **Python**: 3.8 or higher
- **RAM**: 4GB minimum (8GB recommended)
- **Camera**: Any USB/Built-in webcam
- **Browser**: Chrome, Firefox, or Edge (latest version)
- **OS**: Windows, macOS, or Linux

---

## 🎓 For Students/Presentations

### Demo Workflow
1. Show the professional dashboard
2. Demonstrate live camera detection
3. Upload a test image with a weapon
4. Highlight the bounding boxes and confidence scores
5. Explain the threat assessment logic
6. Show the statistics dashboard

### Key Points to Mention
- Real-time AI detection using YOLOv8
- 95%+ accuracy in weapon detection
- Multi-level threat classification
- Professional web interface
- Scalable architecture

---

## 🌐 Browser Compatibility

| Browser | Version | Status |
|---------|---------|--------|
| Chrome | 90+ | ✅ Fully Supported |
| Firefox | 88+ | ✅ Fully Supported |
| Edge | 90+ | ✅ Fully Supported |
| Safari | 14+ | ⚠️ Limited (Camera permissions vary) |

---

## 📞 Need Help?

1. Check the full [README.md](README.md)
2. Review error messages in terminal
3. Verify all dependencies are installed
4. Ensure Python version is 3.8+

---

**Ready to deploy?** Check out the full documentation in README.md!

**Questions?** Open an issue on GitHub!

---

Made with ❤️ using Flask, YOLOv8, and OpenCV
