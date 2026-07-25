# 🚗 YOLOv8 Object Detection & Tracking

A computer vision project that performs **real-time object detection** and **multi-object tracking** on traffic videos using **YOLOv8** and **BoT-SORT**.

This project was developed as part of the **CodeAlpha Artificial Intelligence Internship**.

---

## 📌 Features

- 🚗 Detects cars in traffic videos
- 🎯 Performs real-time object detection using YOLOv8
- 🔄 Tracks detected vehicles using BoT-SORT
- 🆔 Assigns unique tracking IDs to each detected vehicle
- 💾 Saves the processed tracking video automatically
- 🖥️ Displays detection and tracking results in real time

---

## 🛠️ Technologies Used

- Python
- YOLOv8 (Ultralytics)
- OpenCV
- BoT-SORT
- PyTorch

---

## 📂 Project Structure

```text
CodeAlpha_Object_Detection_Tracking/
│
├── images/
│   ├── detection_result.png
│   └── tracking_result.png
│
├── output/
│   └── tracking_result.mp4
│
├── videos/
│   └── traffic.mp4
│
├── detect.py
├── tracking.py
├── README.md
├── requirements.txt
└── yolov8s.pt
```

---

## 📦 Installation

### 1. Clone the repository

```bash
git clone https://github.com/ShahdFayezNegm/CodeAlpha_Object_Detection_Tracking.git
cd CodeAlpha_Object_Detection_Tracking
```

### 2. Install the required packages

```bash
pip install -r requirements.txt
```

---

## ▶️ Run Object Detection

```bash
python detect.py
```

---

## ▶️ Run Object Tracking

```bash
python tracking.py
```

---

## 📸 Results

### Object Detection

<p align="center">
  <img src="images/detection_result.png" width="900">
</p>

---

### Object Tracking

<p align="center">
  <img src="images/tracking_result.png" width="900">
</p>

---

## 📁 Output

The processed tracking video is automatically saved to:

```text
output/tracking_result.mp4
```

---

## 📋 Requirements

Install all dependencies using:

```bash
pip install -r requirements.txt
```

Required packages:

- ultralytics
- opencv-python
- numpy
- torch
- torchvision

---

## 👩‍💻 Author

**Shahd Fayez**

[![GitHub](https://img.shields.io/badge/GitHub-ShahdFayezNegm-181717?style=for-the-badge&logo=github)](https://github.com/ShahdFayezNegm)

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Shahd%20Fayez-0A66C2?style=for-the-badge&logo=linkedin)](https://www.linkedin.com/in/shahd-fayez-70b9a331b/)

---

## 🙏 Acknowledgments

- CodeAlpha Artificial Intelligence Internship
- Ultralytics YOLOv8
- OpenCV
- PyTorch

---

## ⭐ If you found this project helpful, consider giving it a star!