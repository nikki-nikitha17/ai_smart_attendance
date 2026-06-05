"""
Test script to verify installation of all dependencies
Run this before using the main application
"""
import sys

def test_imports():
    """Test if all required packages can be imported"""
    print("Testing package imports...")
    
    packages = {
        'streamlit': 'Streamlit',
        'cv2': 'OpenCV',
        'numpy': 'NumPy',
        'PIL': 'Pillow',
        'face_recognition': 'face_recognition',
        'mediapipe': 'MediaPipe',
        'pandas': 'Pandas',
        'sqlite3': 'SQLite3 (built-in)'
    }
    
    failed = []
    
    for package, name in packages.items():
        try:
            if package == 'cv2':
                import cv2
                print(f"✅ {name} - Version: {cv2.__version__}")
            elif package == 'PIL':
                from PIL import Image
                print(f"✅ {name} - Installed")
            elif package == 'sqlite3':
                import sqlite3
                print(f"✅ {name} - Built-in module")
            else:
                mod = __import__(package)
                version = getattr(mod, '__version__', 'Installed')
                print(f"✅ {name} - Version: {version}")
        except ImportError as e:
            print(f"❌ {name} - NOT INSTALLED")
            failed.append(name)
    
    print("\n" + "="*50)
    
    if failed:
        print(f"❌ Installation incomplete. Missing packages: {', '.join(failed)}")
        print("\nPlease install missing packages using:")
        print("pip install -r requirements.txt")
        return False
    else:
        print("✅ All packages installed successfully!")
        print("\nYou can now run the application using:")
        print("streamlit run app.py")
        return True

def test_camera():
    """Test if camera is accessible"""
    print("\nTesting camera access...")
    try:
        import cv2
        cap = cv2.VideoCapture(0)
        if cap.isOpened():
            ret, frame = cap.read()
            if ret:
                print("✅ Camera is accessible")
                cap.release()
                return True
            else:
                print("⚠️ Camera opened but cannot read frames")
                cap.release()
                return False
        else:
            print("❌ Camera is not accessible")
            return False
    except Exception as e:
        print(f"❌ Camera test failed: {e}")
        return False

def test_face_recognition():
    """Test face recognition module"""
    print("\nTesting face recognition module...")
    try:
        from face_recognition_module import FaceRecognition
        fr = FaceRecognition()
        print("✅ Face recognition module loaded")
        return True
    except Exception as e:
        print(f"❌ Face recognition module failed: {e}")
        return False

def test_liveness_detection():
    """Test liveness detection module"""
    print("\nTesting liveness detection module...")
    try:
        from liveness_detection import LivenessDetector
        ld = LivenessDetector()
        print("✅ Liveness detection module loaded")
        return True
    except Exception as e:
        print(f"❌ Liveness detection module failed: {e}")
        return False

def test_database():
    """Test database module"""
    print("\nTesting database module...")
    try:
        from database import AttendanceDB
        db = AttendanceDB("test_attendance.db")
        print("✅ Database module loaded")
        # Clean up test database
        import os
        if os.path.exists("test_attendance.db"):
            os.remove("test_attendance.db")
        return True
    except Exception as e:
        print(f"❌ Database module failed: {e}")
        return False

if __name__ == "__main__":
    print("="*50)
    print("AI Smart Attendance System - Installation Test")
    print("="*50)
    print(f"Python Version: {sys.version}")
    print("="*50)
    
    results = []
    results.append(test_imports())
    results.append(test_face_recognition())
    results.append(test_liveness_detection())
    results.append(test_database())
    results.append(test_camera())
    
    print("\n" + "="*50)
    print("Test Summary")
    print("="*50)
    
    if all(results):
        print("✅ All tests passed! System is ready to use.")
    else:
        print("⚠️ Some tests failed. Please check the errors above.")
    
    print("="*50)

