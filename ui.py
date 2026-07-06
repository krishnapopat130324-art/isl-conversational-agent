import streamlit as st
import cv2
import numpy as np
import os

from webcam import start_webcam, capture_frame, process_frame, release_webcam
from recognizer import ISLRecognizer
from backend import PublicServiceConnector

# ==================== PAGE CONFIG ====================
st.set_page_config(
    page_title="ISL Conversational Agent",
    page_icon="🤟",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==================== HIDE STREAMLIT DEFAULT HEADER ====================
hide_streamlit_style = """
    <style>
        #MainMenu {visibility: hidden;}
        header {visibility: hidden;}
        footer {visibility: hidden;}
        .stDeployButton {display:none;}
        .stAppToolbar {display:none;}
        .css-18e3th9 {padding-top: 0rem; padding-bottom: 0rem;}
        .css-1d391kg {padding-top: 1rem;}
        .block-container {padding-top: 0.5rem; padding-bottom: 0rem;}
    </style>
"""
st.markdown(hide_streamlit_style, unsafe_allow_html=True)

# ==================== CUSTOM CSS ====================
st.markdown("""
<style>
    /* ===== MAIN ===== */
    .stApp {
        background: #f0f4f8 !important;
    }
    
    /* ===== HEADINGS ===== */
    h1 {
        color: #0a1628 !important;
        font-weight: 700 !important;
        font-size: 1.8rem !important;
        margin-top: 0 !important;
        margin-bottom: 0.1rem !important;
        padding-top: 0 !important;
    }
    
    .subtitle {
        color: #64748b;
        font-size: 0.95rem;
        margin-bottom: 0.8rem;
        margin-top: 0;
    }
    
    .card-title {
        color: #0a1628;
        font-weight: 600;
        font-size: 0.95rem;
        margin-bottom: 6px;
        display: flex;
        align-items: center;
        gap: 6px;
    }
    
    /* ===== CARDS ===== */
    .card {
        background: #ffffff;
        border-radius: 12px;
        padding: 14px 16px 12px 16px;
        box-shadow: 0 1px 3px rgba(0,0,0,0.06);
        border: 1px solid #e2e8f0;
        margin-bottom: 8px;
    }
    
    /* ===== CAMERA PLACEHOLDER ===== */
    .camera-placeholder {
        background: #f7fafc;
        border-radius: 12px;
        border: 2px dashed #cbd5e1;
        padding: 25px 15px;
        text-align: center;
        min-height: 180px;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
    }
    
    .camera-icon {
        font-size: 48px;
        margin-bottom: 4px;
        opacity: 0.5;
    }
    
    .camera-text {
        color: #475569;
        font-size: 14px;
        font-weight: 500;
    }
    
    .camera-subtext {
        color: #94a3b8;
        font-size: 12px;
        margin-top: 2px;
    }
    
    /* ===== BUTTONS ===== */
    .stButton > button {
        border-radius: 8px !important;
        font-weight: 500 !important;
        font-size: 12px !important;
        padding: 4px 12px !important;
        border: 1px solid #d0d5dd !important;
        background: #ffffff !important;
        color: #0a1628 !important;
        transition: all 0.2s ease !important;
        width: 100% !important;
        min-height: 34px !important;
        height: 34px !important;
        line-height: 1 !important;
    }
    
    .stButton > button:hover {
        background: #f1f4f9 !important;
        border-color: #b0b8c4 !important;
    }
    
    .primary-btn > button {
        background: #1a56db !important;
        color: #ffffff !important;
        border-color: #1a56db !important;
    }
    
    .primary-btn > button:hover {
        background: #1e40af !important;
        border-color: #1e40af !important;
    }
    
    .danger-btn > button {
        background: #dc2626 !important;
        color: #ffffff !important;
        border-color: #dc2626 !important;
    }
    
    .danger-btn > button:hover {
        background: #b91c1c !important;
        border-color: #b91c1c !important;
    }
    
    /* ===== RECOGNITION RESULT ===== */
    .result-box {
        background: #f8fafc;
        border-radius: 10px;
        padding: 10px 14px;
        text-align: center;
        border: 2px solid #e2e8f0;
    }
    
    .result-box .sign {
        font-size: 22px;
        font-weight: 700;
        color: #0a1628;
    }
    
    .result-box .confidence {
        font-size: 12px;
        color: #64748b;
    }
    
    .result-box.waiting {
        border-color: #e2e8f0;
        background: #fafcfc;
    }
    
    .result-box.waiting .sign {
        color: #94a3b8;
        font-weight: 400;
    }
    
    /* ===== PROGRESS ===== */
    .stProgress > div > div {
        background: linear-gradient(90deg, #1a56db, #7c3aed) !important;
        border-radius: 6px !important;
        height: 5px !important;
    }
    
    /* ===== RESPONSE ===== */
    .info-msg {
        background: #eff6ff;
        padding: 8px 12px;
        border-radius: 8px;
        border-left: 3px solid #1a56db;
        font-size: 13px;
        color: #0a1628;
        margin: 2px 0;
    }
    
    .success-msg {
        background: #ecfdf5;
        padding: 8px 12px;
        border-radius: 8px;
        border-left: 3px solid #059669;
        font-size: 13px;
        color: #0a1628;
        margin: 2px 0;
    }
    
    .response-item {
        background: #f8fafc;
        padding: 6px 12px;
        border-radius: 6px;
        font-size: 13px;
        color: #0a1628;
        margin: 2px 0;
        border: 1px solid #eef2f6;
    }
    
    .response-item strong {
        color: #1a56db;
    }
    
    .waiting-text {
        background: #f8fafc;
        padding: 10px;
        border-radius: 8px;
        text-align: center;
        color: #94a3b8;
        font-size: 13px;
    }
    
    /* ===== QUICK TEST ===== */
    .test-btn > button {
        background: #f8fafc !important;
        border: 1px solid #e2e8f0 !important;
        border-radius: 8px !important;
        font-weight: 500 !important;
        font-size: 12px !important;
        padding: 6px !important;
        min-height: 34px !important;
        height: 34px !important;
    }
    
    .test-btn > button:hover {
        background: #f1f4f9 !important;
        border-color: #cbd5e1 !important;
    }
    
    /* ===== SIDEBAR ===== */
    .css-1d391kg, .css-1lcbmhc {
        background: #ffffff !important;
        border-right: 1px solid #e2e8f0 !important;
    }
    
    .sidebar-label {
        font-size: 10px;
        color: #94a3b8;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-top: 8px;
        margin-bottom: 4px;
    }
    
    .sidebar-item {
        display: flex;
        align-items: center;
        gap: 8px;
        padding: 4px 10px;
        background: #f8fafc;
        border-radius: 6px;
        margin: 2px 0;
        font-size: 12px;
        color: #0a1628;
        border: 1px solid #f1f4f9;
    }
    
    .status-dot {
        display: inline-block;
        width: 7px;
        height: 7px;
        border-radius: 50%;
        margin-right: 4px;
    }
    
    .status-dot.on {
        background: #059669;
    }
    
    .status-dot.off {
        background: #94a3b8;
    }
    
    .status-row {
        display: flex;
        justify-content: space-between;
        padding: 3px 10px;
        background: #f8fafc;
        border-radius: 6px;
        font-size: 12px;
        margin: 2px 0;
    }
    
    .status-row .label {
        color: #64748b;
    }
    
    .status-row .value {
        color: #0a1628;
        font-weight: 500;
    }
    
    /* ===== FOOTER ===== */
    .footer {
        text-align: center;
        color: #94a3b8;
        font-size: 11px;
        padding: 8px 0 2px 0;
        border-top: 1px solid #e2e8f0;
        margin-top: 10px;
    }
    
    .footer span {
        color: #1a56db;
    }
    
    /* ===== REDUCE SPACING ===== */
    .element-container {
        margin-bottom: 0 !important;
    }
    
    .stMarkdown {
        margin-bottom: 0 !important;
    }
    
    .row-widget.stColumns {
        gap: 4px !important;
    }
    
    .stColumn {
        padding: 0 2px !important;
    }
    
    .stImage {
        margin-bottom: 0 !important;
    }
    
    .stAlert {
        padding: 4px 10px !important;
        margin-bottom: 2px !important;
        font-size: 12px !important;
    }
    
    /* ===== STREAMLIT DEFAULT OVERRIDES ===== */
    .main > div {
        padding-top: 0 !important;
    }
    
    .block-container {
        padding-top: 0.3rem !important;
        padding-bottom: 0 !important;
        padding-left: 0.8rem !important;
        padding-right: 0.8rem !important;
        max-width: 95% !important;
    }
</style>
""", unsafe_allow_html=True)

# ==================== SESSION STATE ====================
if 'camera_running' not in st.session_state:
    st.session_state.camera_running = False
if 'recognized_sign' not in st.session_state:
    st.session_state.recognized_sign = None
if 'confidence' not in st.session_state:
    st.session_state.confidence = 0.0
if 'response' not in st.session_state:
    st.session_state.response = None
if 'cap' not in st.session_state:
    st.session_state.cap = None
if 'recognizer' not in st.session_state:
    st.session_state.recognizer = ISLRecognizer()
if 'backend' not in st.session_state:
    st.session_state.backend = PublicServiceConnector()

# ==================== SIDEBAR ====================
with st.sidebar:
    st.markdown("### 🤟 ISL")
    st.markdown("---")
    
    st.markdown('<div class="sidebar-label">📋 How to Use</div>', unsafe_allow_html=True)
    st.markdown("""
    <div style="background:#f8fafc;padding:8px 12px;border-radius:8px;font-size:12px;color:#334155;line-height:1.6;">
        <b>1.</b> Click "Start"<br>
        <b>2.</b> Make a gesture<br>
        <b>3.</b> AI responds
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown('<div class="sidebar-label">🔤 Signs</div>', unsafe_allow_html=True)
    supported = st.session_state.recognizer.get_supported_signs()
    for sign in supported[:4]:
        st.markdown(f'<div class="sidebar-item">👉 {sign}</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="sidebar-label">🛠️ Services</div>', unsafe_allow_html=True)
    for icon, name in [("🚂", "Railways"), ("🩸", "Blood"), ("🏥", "Hospitals"), ("🆘", "Emergency")]:
        st.markdown(f'<div class="sidebar-item">{icon} {name}</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown('<div class="sidebar-label">📊 Status</div>', unsafe_allow_html=True)
    model_ok = st.session_state.recognizer.is_ready()
    cam_on = st.session_state.camera_running
    st.markdown(f"""
    <div class="status-row"><span class="label">AI</span><span class="value">{'✅ Loaded' if model_ok else '⚠️ Demo'}</span></div>
    <div class="status-row"><span class="label">Camera</span><span class="value"><span class="status-dot {'on' if cam_on else 'off'}"></span>{'ON' if cam_on else 'OFF'}</span></div>
    """, unsafe_allow_html=True)

# ==================== MAIN CONTENT ====================
st.markdown('<h1>🤟 Indian Sign Language Conversational Agent</h1>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Real-time gesture recognition for public services</div>', unsafe_allow_html=True)

# ==================== TWO COLUMNS ====================
col1, col2 = st.columns([3, 2])

# ==================== COLUMN 1: WEBCAM ====================
with col1:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="card-title">📷 Webcam Feed</div>', unsafe_allow_html=True)
    
    camera_placeholder = st.empty()
    
    if not st.session_state.camera_running:
        camera_placeholder.markdown("""
        <div class="camera-placeholder">
            <div class="camera-icon">📷</div>
            <div class="camera-text">Camera is Off</div>
            <div class="camera-subtext">Click "Start" below to begin</div>
        </div>
        """, unsafe_allow_html=True)
    else:
        camera_placeholder.image(
            np.zeros((300, 480, 3), dtype=np.uint8),
            caption="📷 Loading...",
            use_container_width=True
        )
    
    # Buttons
    b1, b2, b3 = st.columns(3)
    with b1:
        st.markdown('<div class="primary-btn">', unsafe_allow_html=True)
        if st.button("▶️ Start", use_container_width=True):
            if not st.session_state.camera_running:
                cap = start_webcam()
                if cap:
                    st.session_state.cap = cap
                    st.session_state.camera_running = True
                    st.rerun()
                else:
                    st.error("❌ Could not start camera")
        st.markdown('</div>', unsafe_allow_html=True)
    with b2:
        st.markdown('<div class="danger-btn">', unsafe_allow_html=True)
        if st.button("⏹️ Stop", use_container_width=True):
            if st.session_state.camera_running:
                release_webcam(st.session_state.cap)
                st.session_state.cap = None
                st.session_state.camera_running = False
                st.session_state.recognized_sign = None
                st.session_state.response = None
                st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
    with b3:
        if st.button("🔄 Clear", use_container_width=True):
            st.session_state.recognized_sign = None
            st.session_state.response = None
            st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)

# ==================== COLUMN 2: RECOGNITION ====================
with col2:
    # Recognition
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="card-title">🧠 AI Recognition</div>', unsafe_allow_html=True)
    
    if st.session_state.recognized_sign:
        conf_pct = st.session_state.confidence * 100
        st.markdown(f"""
        <div class="result-box" style="border-color:#1a56db;">
            <div class="sign">{st.session_state.recognized_sign.upper()}</div>
            <div class="confidence">Confidence: {conf_pct:.1f}%</div>
        </div>
        """, unsafe_allow_html=True)
        st.progress(st.session_state.confidence)
    else:
        st.markdown("""
        <div class="result-box waiting">
            <div class="sign">⏳ Waiting...</div>
            <div class="confidence">Make a gesture</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Response
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="card-title">📤 System Response</div>', unsafe_allow_html=True)
    
    if st.session_state.response:
        if isinstance(st.session_state.response, dict):
            for key, val in st.session_state.response.items():
                if key in ['message', 'msg']:
                    st.markdown(f'<div class="info-msg">{val}</div>', unsafe_allow_html=True)
                elif key in ['status']:
                    st.markdown(f'<div class="success-msg">🚂 {key}: {val}</div>', unsafe_allow_html=True)
                else:
                    st.markdown(f'<div class="response-item"><strong>{key}:</strong> {val}</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="info-msg">{st.session_state.response}</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="waiting-text">⏳ Waiting for input...</div>', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Quick Test
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="card-title">🧪 Quick Test</div>', unsafe_allow_html=True)
    
    q1, q2, q3 = st.columns(3)
    
    def quick_test(sign):
        st.session_state.recognized_sign = sign
        st.session_state.confidence = 0.92
        st.session_state.response = st.session_state.backend.process_request(sign)
        st.rerun()
    
    with q1:
        st.markdown('<div class="test-btn">', unsafe_allow_html=True)
        if st.button("👋 Hello", use_container_width=True):
            quick_test('hello')
        st.markdown('</div>', unsafe_allow_html=True)
    with q2:
        st.markdown('<div class="test-btn">', unsafe_allow_html=True)
        if st.button("🚂 Train", use_container_width=True):
            quick_test('train')
        st.markdown('</div>', unsafe_allow_html=True)
    with q3:
        st.markdown('<div class="test-btn">', unsafe_allow_html=True)
        if st.button("🆘 Help", use_container_width=True):
            quick_test('help')
        st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

# ==================== FOOTER ====================
st.markdown("""
<div class="footer">
    Built with ❤️ using Python, MediaPipe &amp; Streamlit &nbsp;·&nbsp; <span>100% Free</span> &amp; Open Source
</div>
""", unsafe_allow_html=True)

# ==================== CAMERA PROCESSING ====================
if st.session_state.camera_running and st.session_state.cap:
    try:
        frame = capture_frame(st.session_state.cap)
        if frame is not None:
            camera_placeholder.image(
                cv2.cvtColor(frame, cv2.COLOR_BGR2RGB),
                caption="📷 Live Webcam",
                use_container_width=True
            )
            
            processed = process_frame(frame)
            if processed is not None:
                sign, confidence = st.session_state.recognizer.predict(processed)
                if sign != st.session_state.recognized_sign:
                    st.session_state.recognized_sign = sign
                    st.session_state.confidence = confidence
                    st.session_state.response = st.session_state.backend.process_request(sign)
                    st.rerun()
    except Exception as e:
        pass