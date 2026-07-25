from ultralytics import YOLO
import cv2

# Load YOLOv8 model
model = YOLO("yolov8s.pt")

# Open video
video_path = "videos/traffic.mp4"
cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    print("Error: Could not open video.")
    exit()

# Get video size
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

# Create display window
cv2.namedWindow("YOLOv8 Object Detection", cv2.WINDOW_NORMAL)
cv2.resizeWindow("YOLOv8 Object Detection", width, height)

# Classes to detect
# 0 = Person
# 2 = Car
# 3 = Motorcycle
# 5 = Bus
# 7 = Truck
classes_to_detect = [0, 2, 3, 5, 7]

while True:

    ret, frame = cap.read()

    if not ret:
        break

    # Run Detection
    results = model(
        frame,
        conf=0.45,
        imgsz=640,
        classes=classes_to_detect,
        verbose=False
    )

    # Draw detections
    annotated_frame = results[0].plot()

    # Show frame
    cv2.imshow("YOLOv8 Object Detection", annotated_frame)

    # Press Q to quit
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# Release resources
cap.release()
cv2.destroyAllWindows()