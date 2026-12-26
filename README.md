# 🛰️ Sky Image Streak Classifier

### DRDO Internship – Phase 1 | Satellite Streak Detection

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Python-3.x-blue?logo=python](https://img.shields.io/badge/Python-3.x-blue?logo=python)" />
&#x20; \<img src="[https://img.shields.io/badge/OpenCV-Image%20Processing-green?logo=opencv](https://img.shields.io/badge/OpenCV-Image%20Processing-green?logo=opencv)" />
&#x20; \<img src="[https://img.shields.io/badge/NumPy-Computing-013243?logo=numpy](https://img.shields.io/badge/NumPy-Computing-013243?logo=numpy)" />
&#x20; \<img src="[https://img.shields.io/badge/GUI-Tkinter-orange](https://img.shields.io/badge/GUI-Tkinter-orange)" />
&#x20; \<img src="[https://img.shields.io/badge/Project-DRDO%20Internship-red](https://img.shields.io/badge/Project-DRDO%20Internship-red)" />
\</p>

---


## 📌 Overview

The **Sky Image Streak Classifier** is an image-processing-based application developed as part of Phase 1 of my DRDO internship.

The project focuses on identifying satellite streaks in sky images using classical computer vision techniques.

It processes a folder containing multiple sky images, detects potential linear streak patterns, and automatically classifies the images into two categories:

- **Streak:** Images containing detected long linear structures.
- **No Streak:** Images where no qualifying streak is detected.

The application provides a simple graphical user interface (GUI) built using Tkinter, allowing users to select an image folder and monitor the processing progress.

---

## 🎯 Project Objectives

- Detect potential satellite streaks in sky images.
- Apply image preprocessing to reduce noise.
- Identify linear structures using edge and line detection techniques.
- Automate the classification of multiple images.
- Provide an easy-to-use graphical interface for image processing.

---

## ⚙️ Technologies Used

| Technology | Purpose                                     |
| ---------- | ------------------------------------------- |
| Python     | Core programming language                   |
| OpenCV     | Image processing and feature detection      |
| NumPy      | Numerical operations and array manipulation |
| Tkinter    | Graphical User Interface                    |
| OS         | File and directory handling                 |
| Shutil     | Organizing and copying classified images    |

---

## 🔬 Image Processing Workflow

The project follows a sequence of image processing operations to identify potential streaks.

### 1. Image Loading

The input image is loaded using OpenCV.

### 2. Grayscale Conversion

The color image is converted into grayscale to simplify further processing.

### 3. Median Filtering

A median blur filter is applied to reduce salt-and-pepper noise while preserving important linear structures.

### 4. Morphological Opening

A morphological opening operation is performed using a 3×3 kernel to remove small unwanted structures.

### 5. Canny Edge Detection

Canny Edge Detection identifies edges in the preprocessed image.

### 6. Probabilistic Hough Line Transform

The Hough Line Transform (HoughLinesP) detects potential linear structures from the detected edges.

### 7. Streak Classification

The detected line segments are evaluated based on their lengths.

A qualifying line segment of at least 120 pixels is considered a potential streak, and the image is classified accordingly.

### Workflow Diagram

```text
       Input Sky Images
              |
              v
       Grayscale Conversion
              |
              v
        Median Filtering
              |
              v
     Morphological Opening
              |
              v
       Canny Edge Detection
              |
              v
   Probabilistic Hough Transform
              |
              v
      Line Length Evaluation
              |
         +----+----+
         |         |
         v         v
       Streak   No Streak
         |         |
         v         v
      Streak/   No_Streak/
       Folder     Folder
```

---

## 🖥️ Graphical User Interface

The application includes a Tkinter-based GUI with the following features:

- Folder selection through a Browse button.
- Start Processing button.
- Real-time image processing status.
- Progress bar showing processing completion.
- Percentage-based progress indicator.
- Final summary displaying the number of streak and non-streak images.

---

## 📂 Project Structure

```text
DRDO-Phase-1/
│
├── python.py
│
├── README.md
│
└── Input_Images/
    │
    ├── image1.jpg
    ├── image2.jpg
    └── image3.jpg
```

After processing, the application automatically creates:

```text
Input_Images/
│
├── Streak/
│   ├── image1.jpg
│   └── ...
│
└── No_Streak/
    ├── image2.jpg
    └── ...
```

---

## 🚀 Installation and Execution

### Prerequisites

Make sure Python 3.x is installed on your system.

### Step 1: Clone the Repository

```bash
git clone https://github.com/Lakshyabhatt/DRDO-Phase-1.git
```

### Step 2: Navigate to the Project Directory

```bash
cd DRDO-Phase-1
```

### Step 3: Install Required Libraries

```bash
pip install opencv-python numpy
```

**Note:** Tkinter is generally included with standard Python installations.

### Step 4: Run the Application

```bash
python python.py
```

### Step 5: Process Images

1. Launch the application.
2. Click the Browse button.
3. Select the folder containing sky images.
4. Click Start Processing.
5. Monitor the progress bar.
6. Find the classified images inside the automatically generated `Streak` and `No_Streak` folders.

---

## 💡 Key Features

- Automated batch processing of sky images.
- Noise reduction using Median Filtering.
- Small structure removal using Morphological Opening.
- Edge detection using the Canny algorithm.
- Linear feature detection using Hough Transform.
- Automatic image organization.
- User-friendly graphical interface.
- Processing progress monitoring.

---

## 🔮 Future Improvements

- Improve streak detection accuracy.
- Introduce additional filtering techniques to reduce false detections.
- Evaluate different line detection parameters.
- Add visual marking of detected streaks on original images.
- Extend the application to handle more complex sky image datasets.

---

## 👨‍💻 Developer

**Lakshya Bhatt**

B.Tech – Computer Science and Engineering

Graphic Era Hill University, Dehradun

**Project:** DRDO Internship – Phase 1
**Focus:** Satellite Streak Detection using Image Processing

---

\<p align="center">   \<b>Developed as part of my DRDO Internship Project.\</b>   \<br>   Exploring Computer Vision for Satellite Image Analysis. 🛰️ \</p>
