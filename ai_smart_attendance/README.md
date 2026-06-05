# AI-Powered Smart Attendance System

An intelligent attendance management system that automates the traditional attendance process using facial recognition technology. The system captures faces through a webcam or CCTV feed, identifies individuals, and marks attendance in real-time with liveness detection to prevent spoofing.

## Features

- **Facial Recognition**: Automated face detection and recognition using advanced computer vision
- **Liveness Detection**: Prevents spoofing attempts with photos or videos using eye blink and head movement detection
- **Real-time Attendance**: Mark attendance instantly via webcam or CCTV feed
- **Attendance Reports**: View and export attendance records with filtering options
- **Person Management**: Register and manage persons in the system
- **User-friendly Interface**: Modern Streamlit-based web interface

## Technology Stack

- **Python 3.8+**: Core programming language
- **Streamlit**: Web application framework
- **face_recognition**: Face recognition library (uses dlib)
- **MediaPipe**: Face mesh detection for liveness detection
- **OpenCV**: Computer vision and camera handling
- **SQLite**: Database for storing person and attendance data

## Installation

### Prerequisites

- Python 3.8 or higher
- Webcam or CCTV camera access
- Windows/Linux/macOS

### Step 1: Clone or Download the Project

```bash
cd ai_smart_attendance
```

### Step 2: Install Dependencies

**For Windows:**

```bash
pip install -r requirements.txt
```

**Note for dlib installation on Windows:**

If you encounter issues installing dlib, you may need to:

1. Install CMake:
   ```bash
   pip install cmake
   ```

2. Install Visual C++ Build Tools (if needed)

3. Or use a pre-built wheel:
   ```bash
   pip install dlib-binary
   ```

**For Linux/macOS:**

```bash
pip install -r requirements.txt
```

**Note for Linux:**

You may need to install system dependencies:

```bash
# Ubuntu/Debian
sudo apt-get update
sudo apt-get install build-essential cmake
sudo apt-get install libopenblas-dev liblapack-dev
sudo apt-get install libx11-dev libgtk-3-dev

# macOS
brew install cmake
```

### Step 3: Run the Application

```bash
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`

## Usage Guide

### 1. Register a Person

1. Navigate to **"Register Person"** in the sidebar
2. Fill in the required information:
   - Full Name
   - Person ID (unique identifier)
   - Email, Phone, Department (optional)
3. Upload a clear face photo (JPG, JPEG, or PNG)
4. Click **"Register Person"**

**Tips for best results:**
- Use a clear, front-facing photo
- Ensure good lighting
- Face should be clearly visible
- Avoid sunglasses or masks

### 2. Mark Attendance

1. Navigate to **"Mark Attendance"** in the sidebar
2. Select camera source (Webcam or CCTV URL)
3. Click **"Start Camera"**
4. Position yourself in front of the camera
5. Wait for recognition (system needs 5 successful recognitions with liveness verification)
6. Attendance will be automatically marked

**Liveness Detection:**
- The system will detect eye blinks and head movements
- Keep your face steady but natural
- Avoid using photos or videos (they will be detected)

### 3. View Attendance Records

1. Navigate to **"View Attendance"** in the sidebar
2. Apply filters (Person, Date Range) if needed
3. View attendance statistics
4. Download records as CSV if needed

### 4. Manage Persons

1. Navigate to **"Manage Persons"** in the sidebar
2. View all registered persons
3. Delete persons if needed (this will also remove their face data)

## Project Structure

```
ai_smart_attendance/
│
├── app.py                      # Main Streamlit application
├── face_recognition_module.py  # Face recognition functionality
├── liveness_detection.py       # Liveness detection module
├── database.py                 # Database operations
├── requirements.txt            # Python dependencies
├── README.md                   # This file
│
├── attendance.db               # SQLite database (created automatically)
├── registered_faces/           # Directory for registered face images (created automatically)
└── temp_*.jpg                  # Temporary files (created during registration)
```

## Configuration

### Adjust Recognition Sensitivity

In `face_recognition_module.py`, you can adjust the tolerance:

```python
self.tolerance = 0.6  # Lower = more strict, Higher = more lenient
```

### Adjust Liveness Detection

In `liveness_detection.py`, you can modify:

- `EAR_THRESHOLD`: Eye Aspect Ratio threshold for blink detection
- `EAR_CONSECUTIVE_FRAMES`: Number of frames required for blink detection
- `movement_threshold`: Head movement sensitivity

## Troubleshooting

### Camera Not Working

- Check camera permissions
- Ensure no other application is using the camera
- Try restarting the application

### Face Not Recognized

- Ensure good lighting
- Face should be clearly visible and front-facing
- Check if the person is registered
- Try re-registering with a better quality photo

### dlib Installation Issues

- On Windows, try installing `dlib-binary` instead of `dlib`
- On Linux, ensure all system dependencies are installed
- Consider using a virtual environment

### Performance Issues

- Reduce camera resolution in `app.py` (currently set to 640x480)
- Close other applications using the camera
- Ensure adequate system resources

## Security Considerations

- Face data is stored locally in the `registered_faces/` directory
- Database is stored locally in `attendance.db`
- For production use, consider:
  - Encrypting face encodings
  - Using a more secure database
  - Implementing user authentication
  - Adding HTTPS for web access

## Future Enhancements

- Multi-face detection and recognition
- Attendance analytics and insights
- Email notifications
- Mobile app integration
- Cloud storage integration
- Advanced reporting features

## License

This project is open source and available for educational and commercial use.

## Support

For issues or questions, please check the troubleshooting section or create an issue in the project repository.

## Acknowledgments

- Built with Streamlit
- Uses face_recognition library by Adam Geitgey
- MediaPipe by Google for face mesh detection
- OpenCV for computer vision operations

