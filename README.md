# Smart Classroom Attention Analyzer

## Overview

The Smart Classroom Attention Analyzer is a computer vision-based system that evaluates student attentiveness in real time using facial features. The system classifies attention into four categories: Attentive, Distracted, Sleeping, and No Face Detected. It also generates a structured output and visual analysis of attention over time.

This project demonstrates the application of computer vision techniques for behavioral analysis in classroom environments.

---

## Features

* Real-time attention detection using webcam
* Support for pre-recorded video input
* Classification into:

  * Attentive
  * Distracted
  * Sleeping
  * No Face Detected
* CSV-based result storage
* Graphical visualization of attention trends
* Command-line execution without GUI dependency

---

## Project Structure

```
Smart-Classroom-Attention-Analyzer/
│
├── dashboard/
│   └── app.py
│
├── data/
│   └── sample_video.mp4
│
├── models/
│   └── shape_predictor_68_face_landmarks.dat
│
├── output/
│
├── src/
│   ├── main.py
│   ├── detector.py
│   └── utils.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

---

## Installation and Setup

### 1. Clone the Repository

```
git clone https://github.com/<your-username>/Smart-Classroom-Attention-Analyzer
cd Smart-Classroom-Attention-Analyzer
```

### 2. Create Virtual Environment (Recommended)

```
python -m venv venv
```

Activate the environment:

* Windows (PowerShell):

```
venv\Scripts\activate
```

* Git Bash:

```
source venv/Scripts/activate
```

### 3. Install Dependencies

```
pip install -r requirements.txt
```

---

## Execution

### Run with Webcam

```
python src/main.py --video webcam
```

### Run with Sample Video

```
python src/main.py --video data/sample_video.mp4
```

---

## Output

After execution, the following files are generated:

```
output/
├── results.csv
├── graph.png
```

* results.csv contains frame-wise classification
* graph.png shows attention trend over time

---

## Working Principle

1. Video frames are captured using OpenCV
2. Facial landmarks are detected using dlib
3. Eye Aspect Ratio (EAR) is computed
4. Based on thresholds:

   * Low EAR indicates sleeping
   * Significant deviation indicates distraction
   * Stable condition indicates attentiveness
5. Results are stored in CSV format
6. A graph is generated for visualization

---

## Applications

* Smart classroom monitoring
* Online learning engagement analysis
* Driver drowsiness detection
* Workplace productivity monitoring

---

## Notes

* Ensure the model file is present at:

```
models/shape_predictor_68_face_landmarks.dat
```

* Press ESC to exit the video window
* Ensure the webcam is not being used by another application

---

## Author

Gaurav Jain
VIT Bhopal

---

## Conclusion

This project demonstrates how computer vision techniques can be effectively used to analyze attention in real-time scenarios, enabling smarter and more adaptive learning environments.
