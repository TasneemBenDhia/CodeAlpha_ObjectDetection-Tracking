# Real-Time Object Detection and Tracking

## Overview

This project is a real-time object detection and tracking pipeline built using Python, OpenCV, and the Ultralytics YOLOv8 library. It captures live video from a webcam or a video file, detects objects in each frame using a pre-trained YOLO model, and tracks them across frames using the BoT-SORT algorithm, assigning a unique ID to every detected object.

This project was developed as part of an AI internship at CodeAlpha.

---

## Features

- **Real-Time Video Input:** Captures and processes a live webcam feed frame by frame using OpenCV.
- **Pre-Trained Object Detection:** Uses YOLOv8 Nano (`yolov8n.pt`) trained on the COCO dataset, capable of recognizing 80 object classes including people, phones, cars, animals, and more.
- **Bounding Box Annotation:** Draws labeled bounding boxes around every detected object directly on the video frame.
- **Object Tracking:** Applies BoT-SORT (a modern evolution of the SORT algorithm) via Ultralytics to assign and maintain consistent unique Tracking IDs as objects move across frames.
- **Live Display:** Renders the annotated output in a real-time video window.

---

## How It Works

1. OpenCV opens the webcam and reads the video stream one frame at a time.
2. Each frame is passed to the YOLOv8 model, which detects objects and returns their bounding box coordinates and class labels.
3. The BoT-SORT tracker compares bounding boxes between the current and previous frames using **Intersection over Union (IoU)**: if the overlap between two boxes is high enough, the algorithm considers them the same object and keeps the same Tracking ID.
4. The annotated frame (with boxes, labels, and IDs) is displayed in real time.

---

## Tech Stack

| Tool | Purpose |
|---|---|
| Python | Core programming language |
| OpenCV (`opencv-python`) | Webcam access, frame reading, and display |
| Ultralytics (`ultralytics`) | YOLOv8 model loading, inference, and BoT-SORT tracking |

---

## Prerequisites

Make sure you have Python installed, then install the required libraries:

```bash
pip install ultralytics opencv-python
```

---

## Project Structure

```
Object Detection project/
├── tracker.py       # Main script: detection + tracking pipeline
├── yolov8n.pt       # YOLOv8 Nano model weights (auto-downloaded on first run)
└── README.md        # Project documentation
```

---

## How to Run

1. Clone this repository:
   ```bash
   git clone https://github.com/TasneemBenDhia/CodeAlpha_ObjectDetection-Tracking.git
   cd CodeAlpha_ObjectDetection-Tracking
   ```

2. Install dependencies:
   ```bash
   pip install ultralytics opencv-python
   ```

3. Run the script:
   ```bash
   python tracker.py
   ```

4. A window will open showing your webcam feed with live bounding boxes, class labels, and tracking IDs.

5. Press **Q** to quit the application.

> **Note:** The first time you run the script, it will automatically download the `yolov8n.pt` model weights (~6 MB). An internet connection is required for this initial step only.

---

## Switching to a Video File

To run detection on a video file instead of your webcam, open `tracker.py` and change this line:

```python
# Webcam (default)
cap = cv2.VideoCapture(0)

# Video file
cap = cv2.VideoCapture('your_video.mp4')
```

---

## The 80 COCO Object Classes

The model recognizes objects from the COCO dataset, including:
`person, bicycle, car, motorbike, bus, truck, bird, cat, dog, horse, backpack, umbrella, handbag, cell phone, laptop, keyboard, tv, chair, bottle, cup` and 60 more.

Objects outside these 80 classes will not be detected.

---

## Acknowledgments

- [Ultralytics YOLOv8](https://github.com/ultralytics/ultralytics)
- [COCO Dataset](https://cocodataset.org/)
- CodeAlpha AI Internship Program
