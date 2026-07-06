import os
import subprocess

print("="*50)
print("🤟 INDIAN SIGN LANGUAGE CONVERSATIONAL AGENT")
print("="*50)
print("\n🚀 Starting application...")
print("📌 Run: streamlit run ui.py")
print("="*50)

# Run the app
try:
    subprocess.run(["streamlit", "run", "ui.py"])
except Exception as e:
    print(f"❌ Error: {e}")
    print("Please run: streamlit run ui.py")