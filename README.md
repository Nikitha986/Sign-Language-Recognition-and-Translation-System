# Sign Language Recognition and Translation System

A computer vision and machine learning-based project designed to recognize hand gestures and support communication through text, speech and language translation.

## Overview

The Sign Language Recognition and Translation System uses real-time webcam input, MediaPipe hand landmark detection and machine learning models to identify hand gestures.

The project includes separate implementations for one-hand and two-hand gesture recognition, along with speech generation and a virtual communication interface.

## Key Features

- **Real-Time Hand Detection:** Detects hand landmarks using MediaPipe and OpenCV.
- **One-Hand Gesture Recognition:** Uses a trained Support Vector Machine (SVM) model to classify one-hand gestures.
- **Two-Hand Gesture Recognition:** Includes a separate SVM-based recognition pipeline for two-hand gestures.
- **Gesture-to-Speech Conversion:** Converts recognized gesture labels or mapped phrases into spoken audio.
- **Virtual Communication Interface:** Provides a graphical interface for capturing gestures and constructing text.
- **Language Translation:** Includes translation and speech-generation functionality for supported languages.
- **Gesture Visualization:** Displays detected hand landmarks and gesture-related visual assets.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Computer Vision | OpenCV |
| Hand Tracking | MediaPipe |
| Machine Learning | Scikit-learn, SVM |
| Deep Learning | TensorFlow / Keras |
| Data Processing | NumPy, Pandas |
| Speech Generation | gTTS, Pygame |
| Audio Processing | Mutagen |
| Application Interface | Tkinter, Flask |
| Generative AI | Google Gemini API |
| Translation | Google Translate |

## Project Structure

```text
Sign-Language-Recognition-and-Translation-System/
│
├── virtual-communication/
│   ├── app.py
│   ├── main2.py
│   ├── hand_recognition.py
│   ├── gesture_to_voice.py
│   ├── gesture.names
│   ├── model.pkl
│   ├── one_hand.pkl
│   ├── two_hand.pkl
│   ├── mp_hand_gesture/
│   ├── templates/
│   └── static/
│
├── two-hand/
│   ├── dataset.py
│   ├── train.ipynb
│   ├── two_hand_recognition.py
│   ├── two_hand_to_csv.py
│   ├── two_hand.pkl
│   ├── requirements.txt
│   └── demo.jpg
│
└── README.md
```

## How It Works

### 1. Hand Detection
The webcam captures hand movements, and MediaPipe identifies hand landmarks.

### 2. Feature Extraction
Landmark coordinates are processed into numerical features for machine learning prediction.

### 3. Gesture Classification
Trained SVM models classify the extracted features into gesture labels.

### 4. Communication Output
Recognized gesture labels are displayed and can be converted into speech. The virtual communication module also includes sentence construction and translation functionality.

## Machine Learning Approach

The project uses separate trained models for one-hand and two-hand recognition.

- One-hand recognition uses 63 landmark coordinate features.
- Two-hand recognition uses a 189-feature representation in the recognition implementation.
- SVM is used for gesture classification.

The training notebook and dataset preprocessing scripts are included in the repository.

## Dataset

The processed two-hand dataset CSV is not included because of its large file size.

It can be generated using the provided dataset collection and preprocessing scripts.

Relevant files:
- `dataset.py`
- `two_hand_to_csv.py`
- `train.ipynb`

## Configuration

The Gemini API integration requires an API key.

For security, API credentials should be stored in environment variables rather than hardcoded in Python files.

Never commit personal API keys, passwords or private database files to GitHub.

## Future Improvements

- Improve gesture recognition accuracy and robustness.
- Expand the gesture vocabulary.
- Improve sentence formation and contextual understanding.
- Enhance the user interface and accessibility.
- Evaluate the models using accuracy, precision, recall and F1-score.
- Improve application security and deployment readiness.

## Project Status

Developed as an AI/ML engineering project. Further improvements, testing and optimization are ongoing.

## Author

**Nikitha R**

GitHub: [Nikitha986](https://github.com/Nikitha986)
