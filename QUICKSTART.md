# Quick Start Guide

Get your AI Smart Attendance System up and running in 5 minutes!

## Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

**Note:** If you encounter issues with `dlib` on Windows, try:
```bash
pip install dlib-binary
```

## Step 2: Test Installation (Optional)

```bash
python test_installation.py
```

This will verify that all packages are installed correctly.

## Step 3: Run the Application

```bash
streamlit run app.py
```

The application will automatically open in your web browser.

## Step 4: Register Your First Person

1. Click on **"Register Person"** in the sidebar
2. Fill in:
   - **Full Name**: e.g., "John Doe"
   - **Person ID**: e.g., "EMP001" (must be unique)
   - Upload a clear face photo
3. Click **"Register Person"**

## Step 5: Mark Attendance

1. Click on **"Mark Attendance"** in the sidebar
2. Click **"Start Camera"**
3. Position yourself in front of the camera
4. Wait for recognition (5 successful detections needed)
5. Attendance will be automatically marked!

## Step 6: View Attendance

1. Click on **"View Attendance"** in the sidebar
2. Use filters to find specific records
3. Download as CSV if needed

## Troubleshooting

### Camera not working?
- Check camera permissions
- Close other apps using the camera
- Try restarting the application

### Face not recognized?
- Ensure good lighting
- Face should be clearly visible
- Try re-registering with a better photo

### Installation errors?
- See `SETUP.md` for detailed installation instructions
- Make sure Python 3.8+ is installed
- Use a virtual environment (recommended)

## Next Steps

- Register more people
- Set up CCTV feed (if needed)
- Customize recognition sensitivity
- Export attendance reports

For more details, see `README.md` and `SETUP.md`.

