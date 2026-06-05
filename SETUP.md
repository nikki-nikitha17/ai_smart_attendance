# Setup Guide

## Quick Start

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Application

```bash
streamlit run app.py
```

## Detailed Installation

### Windows Installation

1. **Install Python 3.8+**
   - Download from [python.org](https://www.python.org/downloads/)
   - Make sure to check "Add Python to PATH" during installation

2. **Install CMake (for dlib)**
   ```bash
   pip install cmake
   ```

3. **Install Visual C++ Build Tools** (if dlib installation fails)
   - Download from [Microsoft Visual C++ Build Tools](https://visualstudio.microsoft.com/downloads/#build-tools-for-visual-studio-2022)
   - Install "C++ build tools" workload

4. **Install Python Packages**
   ```bash
   pip install -r requirements.txt
   ```

   **Alternative for dlib on Windows:**
   ```bash
   pip install dlib-binary
   ```

### Linux Installation

1. **Install System Dependencies**
   ```bash
   # Ubuntu/Debian
   sudo apt-get update
   sudo apt-get install build-essential cmake
   sudo apt-get install libopenblas-dev liblapack-dev
   sudo apt-get install libx11-dev libgtk-3-dev
   sudo apt-get install python3-dev
   ```

2. **Install Python Packages**
   ```bash
   pip install -r requirements.txt
   ```

### macOS Installation

1. **Install Homebrew** (if not installed)
   ```bash
   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
   ```

2. **Install System Dependencies**
   ```bash
   brew install cmake
   ```

3. **Install Python Packages**
   ```bash
   pip install -r requirements.txt
   ```

## Virtual Environment (Recommended)

It's recommended to use a virtual environment to avoid conflicts:

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/macOS:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Troubleshooting

### Issue: dlib installation fails

**Solution 1 (Windows):**
```bash
pip install dlib-binary
```

**Solution 2:**
- Install CMake first: `pip install cmake`
- Install Visual C++ Build Tools (Windows)
- Install system dependencies (Linux/macOS)

### Issue: Camera not detected

- Check camera permissions in system settings
- Ensure no other application is using the camera
- Try a different camera index in the code (0, 1, 2, etc.)

### Issue: Face recognition not working

- Ensure face_recognition library is properly installed
- Check that registered_faces directory exists
- Verify face images are in correct format (JPG, JPEG, PNG)

### Issue: MediaPipe errors

- Update MediaPipe: `pip install --upgrade mediapipe`
- Check Python version (requires 3.8+)

## Testing the Installation

After installation, test the system:

1. Run the application: `streamlit run app.py`
2. Navigate to "Register Person"
3. Register a test person with a clear face photo
4. Go to "Mark Attendance" and test recognition

## System Requirements

- **Python**: 3.8 or higher
- **RAM**: Minimum 4GB (8GB recommended)
- **Camera**: Webcam or CCTV camera with RTSP/HTTP support
- **OS**: Windows 10+, Linux, or macOS

