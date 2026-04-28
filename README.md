# 🚦 Traffic Violation Detection System

A computer vision-based system for detecting traffic violations from images, powered by [Roboflow](https://roboflow.com/). Currently detects **helmet violations** (riders without helmets), with planned support for additional violation types.

---

## 📋 Table of Contents

- [Features](#features)
- [Project Structure](#project-structure)
- [Requirements](#requirements)
- [Installation](#installation)
- [Usage](#usage)
- [Output](#output)
- [Violation Log Format](#violation-log-format)
- [Roadmap](#roadmap)
- [How It Works](#how-it-works)

---

## ✅ Features

- Detects riders **without helmets** using a trained Roboflow model
- Draws bounding boxes with class labels and confidence scores on images
- Saves annotated images to a results folder
- Exports a structured **CSV violation log** with detection coordinates
- Prints a **summary count** of helmet vs. no-helmet detections

---

## 📁 Project Structure

```
project/
│
├── test_images/          # Input images for detection
├── results/              # Annotated output images (auto-created)
├── violations.csv        # CSV log of no-helmet violations (auto-created)
├── main.py               # Main detection script
└── README.md
```

---

## 🛠 Requirements

- Python 3.8+
- [Pillow](https://pypi.org/project/Pillow/)
- [inference-sdk](https://pypi.org/project/inference-sdk/) (Roboflow)

Install dependencies:

```bash
pip install pillow inference-sdk
```

---

## ⚙️ Installation

1. **Clone or download** this repository.

2. **Add your input images** to the `test_images/` folder (supported formats: `.jpg`, `.jpeg`, `.png`).

3. **Set your Roboflow API key** in `main.py`:



> 💡 Get your API key from [app.roboflow.com](https://app.roboflow.com) under your account settings.

---

## ▶️ Usage

```bash
python main.py
```

This will:
1. Run inference on all images in `test_images/`
2. Save annotated images (with bounding boxes) to `results/`
3. Generate `violations.csv` with details of no-helmet violations
4. Print a detection summary to the console

---

## 📤 Output

### Annotated Images
Each processed image is saved to the `results/` folder with red bounding boxes drawn around detected objects, labeled with the class name and confidence score.

### Console Summary
```
🔍 Processed: image1.jpg — 3 detections
✅ All images processed! Check the 'results/' folder.
📊 Helmet detections: 5
📊 No Helmet violations: 3
📝 Violation log saved to violations.csv
```

---

## 📄 Violation Log Format

`violations.csv` logs every **"Without Helmet"** detection with the following columns:

| Column     | Description                              |
|------------|------------------------------------------|
| Image      | Source filename                          |
| Class      | Detection class (`Without Helmet`)       |
| Confidence | Model confidence score (0.0 – 1.0)       |
| X          | Bounding box center X (pixels)           |
| Y          | Bounding box center Y (pixels)           |
| Width      | Bounding box width (pixels)              |
| Height     | Bounding box height (pixels)             |

**Example:**
```
Image,Class,Confidence,X,Y,Width,Height
10.jpeg,Without Helmet,0.81,75,44,35,48
2.jpeg,Without Helmet,0.72,164,30,25,34
```

---

## 🗺 Roadmap

Planned violation types for future releases:

- [x] No Helmet detection
- [ ] Triple riding detection
- [ ] Wrong-way / opposite direction riding
- [ ] Signal jumping detection
- [ ] No seatbelt detection
- [ ] Mobile phone usage while driving
- [ ] Dashboard / violation report generation (PDF/HTML)
- [ ] Real-time video stream support

---

## 🧠 How It Works

1. **Image loading** — Images from `test_images/` are validated and loaded using Pillow.
2. **Inference** — Each image is sent to Roboflow's serverless inference endpoint using the `helmet-detection-dhjb9/1` model.
3. **Annotation** — Bounding boxes and labels are drawn over detections using `ImageDraw`.
4. **Logging** — Detections classified as `Without Helmet` are written to `violations.csv`.
5. **Summary** — Total counts for helmeted vs. non-helmeted riders are printed to the console.

---

## 📌 Notes

- The system skips corrupted or unreadable image files automatically.
- The `results/` folder is created automatically if it doesn't exist.
- Currently the model used is `helmet-detection-dhjb9/1` from Roboflow. You can swap this with any compatible Roboflow model by updating the `model_id` parameter.

---

