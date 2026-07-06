import cv2

def start_webcam():
    """Opens webcam and captures frames"""
    # Try multiple camera indices
    for i in range(3):
        cap = cv2.VideoCapture(i)
        if cap.isOpened():
            print(f"✅ Webcam found at index {i}")
            cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
            cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
            return cap
        else:
            cap.release()
    
    print("❌ Error: Could not open webcam")
    print("💡 Make sure your webcam is connected")
    print("💡 Check if another app is using the camera (like Camera app)")
    print("💡 Try restarting your computer")
    return None

def capture_frame(cap):
    """Captures a single frame from webcam"""
    if cap is None:
        return None
    
    ret, frame = cap.read()
    if not ret:
        print("❌ Failed to capture frame")
        return None
    
    return frame

def process_frame(frame):
    """Processes frame for AI input"""
    if frame is None:
        return None
    
    # Resize to 64x64
    processed = cv2.resize(frame, (64, 64))
    # Convert to RGB
    processed = cv2.cvtColor(processed, cv2.COLOR_BGR2RGB)
    # Normalize to [0,1]
    processed = processed / 255.0
    
    return processed

def release_webcam(cap):
    """Releases webcam"""
    if cap:
        cap.release()
        cv2.destroyAllWindows()
        print("✅ Webcam released")