from ultralytics import YOLO
import cv2
import os

# Load YOLOv8 model
model = YOLO("yolov8s.pt")

# Video path
video_path = "videos/traffic.mp4"

# Open video
cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    print("Error: Could not open video.")
    exit()

# Video properties
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = cap.get(cv2.CAP_PROP_FPS)

# Create output folder
os.makedirs("output", exist_ok=True)

# Output video path
output_path = "output/tracking_result.mp4"

# Video writer
fourcc = cv2.VideoWriter_fourcc(*"mp4v")
out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))

# Create display window
cv2.namedWindow("YOLOv8 + BoT-SORT Tracking", cv2.WINDOW_NORMAL)
cv2.resizeWindow("YOLOv8 + BoT-SORT Tracking", width, height)

# Run tracking
results = model.track(
    source=video_path,

    # Tracker
    tracker="botsort.yaml",
    persist=True,
    stream=True,

    # Detection settings
    imgsz=640,
    conf=0.35,
    iou=0.50,

    # Detect only these classes
    # Person, Car, Motorcycle, Bus, Truck
    classes=[0, 2, 3, 5, 7],

    verbose=False
)

# Process frames
for result in results:

    # Draw tracking results
    annotated_frame = result.plot(
        line_width=2,
        font_size=0.7
    )

    # Save frame
    out.write(annotated_frame)

    # Display frame
    cv2.imshow("YOLOv8 + BoT-SORT Tracking", annotated_frame)

    # Exit on Q
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# Release resources
cap.release()
out.release()
cv2.destroyAllWindows()

print("\nTracking completed successfully!")
print(f"Saved video: {output_path}")