import cv2
from ultralytics import YOLO

# 1. Load a pre-trained YOLO model 
# (YOLOv8 Nano 'yolov8n.pt' is lightweight, fast, and perfect for real-time webcam processing)
model = YOLO('yolov8n.pt') 

# 2. Set up real-time video input using OpenCV 
# (0 targets your default webcam. Replace 0 with 'video.mp4' to read a file instead)
cap = cv2.VideoCapture(0)

print("Starting video stream... Press 'q' to quit.")

while cap.isOpened():
    # Read a single frame from the video feed
    success, frame = cap.read()
    if not success:
        print("Failed to grab frame or video ended.")
        break

    # 3 & 4. Detect objects and apply tracking
    # The .track() method natively applies BoT-SORT (a modern, upgraded version of SORT).
    # persist=True is the magic word: it tells the algorithm to remember objects 
    # from previous frames to keep the Tracking IDs consistent.
    results = model.track(frame, persist=True)

    # 5. Display the output with labels, bounding boxes, and Tracking IDs
    # The .plot() function takes the raw data and automatically draws the boxes and IDs onto the frame
    annotated_frame = results[0].plot()

    # Show the video feed in a window named "Real-Time Object Tracking"
    cv2.imshow("Real-Time Object Tracking", annotated_frame)

    # Break the loop and close the script if you press the 'q' key
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Clean up resources
cap.release()
cv2.destroyAllWindows()