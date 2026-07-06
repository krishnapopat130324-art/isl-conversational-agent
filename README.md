# 🤟 Indian Sign Language (ISL) Conversational Agent

> **An AI-powered real-time Indian Sign Language (ISL) recognition system that enables deaf and hard-of-hearing individuals to access essential public services independently through hand gesture recognition.**

![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.58-red.svg)
![MediaPipe](https://img.shields.io/badge/MediaPipe-0.10-green.svg)
![scikit-learn](https://img.shields.io/badge/scikit--learn-Latest-orange.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Status](https://img.shields.io/badge/Status-Complete-success.svg)

---

# 📖 Table of Contents

- 📌 Overview
- ✨ Features
- 🎯 Use Cases
- 🚀 Installation
- 🧪 Application Workflow
- 💻 Tech Stack
- 📁 Project Structure
- 🤖 Supported ISL Gestures
- 🔄 How Recognition Works
- 🧪 Testing
- 📸 Screenshots
- 📊 Performance
- 🚀 Deployment
- 👨‍💻 Author
- ⭐ Support

---

# 📌 Overview

Communication barriers often prevent **deaf and hard-of-hearing individuals** from independently accessing essential public services.

The **Indian Sign Language (ISL) Conversational Agent** bridges this gap by translating hand gestures into meaningful commands using **Artificial Intelligence, Computer Vision, and Machine Learning**.

Using a standard webcam, the application recognizes **Indian Sign Language (ISL)** gestures in real time and instantly provides information related to:

- 🚂 Indian Railways
- 🩸 Blood Banks
- 🏥 Nearby Hospitals
- 🆘 Emergency Helplines

The system is lightweight, fast, completely open-source, and requires only a webcam to operate.

---

# ✨ Features

## 🖐️ Gesture Recognition

- ✅ Real-time hand tracking using **MediaPipe**
- ✅ Detection of **21 hand landmarks**
- ✅ AI-powered gesture recognition
- ✅ Supports **7+ Indian Sign Language gestures**

---

## 🏛️ Public Service Integration

- 🚂 Train Status Information
- 🩸 Blood Bank Search
- 🏥 Nearby Hospital Information
- 🆘 Emergency Helpline Assistance

---

## 🎨 User Experience

- Professional Streamlit dashboard
- Responsive interface
- Live webcam preview
- Instant gesture prediction
- Quick Test buttons
- Clean light-themed UI

---

## ⚡ AI Capabilities

- Real-time gesture classification
- Machine Learning powered predictions
- Low latency recognition
- Webcam-based interaction
- No expensive hardware required

---

# 🎯 Use Cases

## 👨‍🦽 Accessibility

- Independent communication
- Public service accessibility
- Daily assistance

---

## 🏥 Healthcare

- Hospital assistance
- Blood bank information
- Emergency guidance

---

## 🚉 Transportation

- Railway information
- Travel assistance
- Public transport support

---

## 🎓 Education

- Computer Vision learning
- Machine Learning projects
- Accessibility research
- AI demonstrations

---

# 🚀 Installation

## Clone Repository

```bash
git clone https://github.com/krishnapopat130324-art/isl-conversational-agent.git
cd isl-conversational-agent
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Download Dataset

```bash
python download_data.py
```

---

## Train AI Model

```bash
python train_model.py
```

---

## Run the Application

```bash
streamlit run ui.py
```

Open your browser:

```text
http://localhost:8501
```

---

# 🧪 Application Workflow

1. Launch the Streamlit application.
2. Allow webcam access.
3. Click **Start Camera**.
4. Perform an ISL gesture.
5. MediaPipe detects hand landmarks.
6. The trained Machine Learning model predicts the gesture.
7. The system retrieves the corresponding public service information.
8. Results appear instantly on the dashboard.

---

# 💻 Tech Stack

## Programming Language

| Technology | Purpose |
|------------|---------|
| Python 3.11+ | Core Programming Language |

---

## Artificial Intelligence

| Technology | Purpose |
|------------|---------|
| MediaPipe | Hand Tracking |
| scikit-learn | Gesture Classification |
| OpenCV | Image Processing |
| NumPy | Numerical Computing |
| Pandas | Data Handling |

---

## Frontend

| Technology | Purpose |
|------------|---------|
| Streamlit | Web Dashboard |

---

## Development Tools

- Git
- GitHub
- VS Code

---

# 📁 Project Structure

```text
isl-conversational-agent/
│
├── data/                       # Dataset (labels.csv)
├── models/                     # Trained AI Model (isl_model.pkl)
│
├── ui.py                       # Main Streamlit application
├── webcam.py                   # Webcam capture & processing
├── recognizer.py               # Gesture recognition engine
├── backend.py                  # Railway, Hospital & Blood Bank services
├── train_model.py              # Train Machine Learning model
├── download_data.py            # Generate sample dataset
│
├── requirements.txt            # Python dependencies
├── setup.py                    # Package setup
└── README.md                   # Project documentation
```

---

# 🤖 Supported ISL Gestures

The AI model currently recognizes gestures such as:

- 👋 Hello
- 🚂 Train
- 🩸 Blood
- 🏥 Hospital
- 🆘 Help
- 🙏 Thank You
- 📍 Status

Additional gestures can easily be added by expanding the training dataset.

---

# 🔄 How Recognition Works

```text
Webcam
   │
   ▼
MediaPipe Hand Tracking
   │
   ▼
21 Hand Landmarks
   │
   ▼
Feature Extraction
   │
   ▼
scikit-learn Model
   │
   ▼
Gesture Prediction
   │
   ▼
Public Service Response
```

---

# 🧪 Testing

## Quick Test

Without using the webcam, you can test:

- 🚂 Train Information
- 🩸 Blood Bank Lookup
- 🏥 Hospital Search
- 🆘 Emergency Help

using the built-in **Quick Test** buttons.

---

## Webcam Test

1. Start Camera
2. Show one supported gesture
3. Wait for prediction
4. View the service response
---

# 📊 Performance

| Metric | Value |
|---------|-------|
| Recognition Speed | Real-Time |
| Hand Landmarks | 21 |
| Supported Gestures | 7+ |
| Webcam Required | Yes |
| AI Model | scikit-learn |
| Interface | Streamlit |

---

# 🚀 Deployment

## Local Deployment

```bash
streamlit run ui.py
```

---

## Streamlit Cloud

1. Push the repository to GitHub.
2. Connect the repository to Streamlit Cloud.
3. Deploy the application.
4. Share the generated application URL.

---

## Docker (Optional)

```dockerfile
FROM python:3.11

WORKDIR /app

COPY . .

RUN pip install -r requirements.txt

EXPOSE 8501

CMD ["streamlit", "run", "ui.py"]
```


# 👨‍💻 Author

**Krishna Popat**

---

# ⭐ Support

If you found this project helpful, please consider giving it a ⭐ on GitHub.

Your support helps improve accessibility-focused AI projects and encourages future development.

---

<div align="center">

## ❤️ Built with AI, Computer Vision, and Accessibility in mind for the Indian Sign Language Community.

**⭐ Star this repository if you found it useful! ⭐**

</div>
