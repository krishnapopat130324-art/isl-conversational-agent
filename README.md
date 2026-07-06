🤟 Indian Sign Language (ISL) Conversational Agent

An AI-powered real-time Indian Sign Language (ISL) recognition system that enables deaf and hard-of-hearing individuals to access essential public services independently through hand gesture recognition.










📖 Table of Contents
Overview
Features
Use Cases
Installation
Usage
Tech Stack
Project Structure
Application Workflow
Model Training
Testing
Deployment
Contributing
License
Support
📌 Overview

Communication barriers often prevent deaf and hard-of-hearing individuals from independently accessing public services.

Indian Sign Language (ISL) Conversational Agent bridges this gap by translating hand gestures into meaningful commands using Artificial Intelligence, Computer Vision, and Machine Learning.

Using a standard webcam, the application recognizes Indian Sign Language gestures in real time and provides instant responses for services such as railway information, nearby hospitals, blood banks, and emergency assistance.

The entire system is lightweight, easy to use, and built completely with open-source technologies.

✨ Features
🖐️ Gesture Recognition
Real-time hand tracking using MediaPipe
Detection of 21 hand landmarks
AI-powered gesture recognition
Supports 7+ Indian Sign Language gestures
🏛️ Public Service Integration
🚂 Train Status Information
🩸 Blood Bank Search
🏥 Nearby Hospital Information
🆘 Emergency Helpline Assistance
🎨 User Experience
Professional Streamlit interface
Responsive dashboard
Live webcam preview
Instant gesture prediction
Quick test buttons
Clean light-themed UI
⚡ AI Capabilities
Real-time gesture classification
Machine Learning powered predictions
Low latency recognition
Webcam-based interaction
No expensive hardware required
🎯 Use Cases
👨‍🦽 Accessibility
Independent communication
Public service accessibility
Daily assistance
🏥 Healthcare
Hospital assistance
Blood bank information
Emergency guidance
🚉 Transportation
Railway information
Travel assistance
Public transport support
🎓 Education
Computer Vision learning
Machine Learning projects
Accessibility research
AI demonstrations
🚀 Installation
Clone Repository
git clone https://github.com/krishnapopat130324-art/isl-conversational-agent.git
cd isl-conversational-agent
Create Virtual Environment
Windows
python -m venv .venv
.venv\Scripts\activate
Linux / Mac
python3 -m venv .venv
source .venv/bin/activate
Install Dependencies
pip install -r requirements.txt
Download Dataset
python download_data.py
Train AI Model
python train_model.py
Run Application
streamlit run ui.py

Open your browser:

http://localhost:8501
🧪 Application Workflow
Launch the Streamlit application.
Allow webcam access.
Click Start Camera.
Perform an ISL gesture.
MediaPipe detects hand landmarks.
The trained ML model predicts the gesture.
The system retrieves the corresponding service information.
Results appear instantly on the dashboard.
💻 Tech Stack
Programming Language
Technology	Purpose
Python 3.11+	Core Programming Language
Artificial Intelligence
Technology	Purpose
MediaPipe	Hand Tracking
scikit-learn	Gesture Classification
OpenCV	Image Processing
NumPy	Numerical Computing
Pandas	Data Handling
Frontend
Technology	Purpose
Streamlit	Web Dashboard
Development Tools
Git
GitHub
VS Code
📁 Project Structure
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
🤖 Supported ISL Gestures

The AI model currently recognizes gestures such as:

👋 Hello
🚂 Train
🩸 Blood
🏥 Hospital
🆘 Help
🙏 Thank You
📍 Status

Additional gestures can easily be added by expanding the training dataset.

🔄 How Recognition Works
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
🧪 Testing
Quick Test

Without using the webcam, you can:

Test train information
Test blood bank lookup
Test emergency help
Test hospital search

using the built-in Quick Test buttons.

Webcam Test
Start Camera
Show one supported gesture
Wait for prediction
View service response
📸 Screenshots

Replace these placeholders with actual screenshots after deployment.

Dashboard	Webcam Recognition
dashboard.png	recognition.png
📊 Performance
Metric	Value
Recognition Speed	Real-Time
Hand Landmarks	21
Supported Gestures	7+
Webcam Required	Yes
AI Model	scikit-learn
Interface	Streamlit
🚀 Deployment
Local Deployment
streamlit run ui.py
Streamlit Cloud
Push repository to GitHub
Connect repository to Streamlit Cloud
Deploy
Share the generated application URL
Docker (Optional)
FROM python:3.11

WORKDIR /app

COPY . .

RUN pip install -r requirements.txt

EXPOSE 8501

CMD ["streamlit","run","ui.py"]

👨‍💻 Author

Krishna Popat

⭐ Support

If you found this project useful, please consider giving it a ⭐ on GitHub.

Your support helps improve accessibility-focused AI projects and encourages further development.

❤️ Built with AI, Computer Vision, and Accessibility in mind for the Indian Sign Language Community.
