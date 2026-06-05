"""
AI-Powered Smart Attendance System
Main Streamlit Application
"""
import streamlit as st
import cv2
import numpy as np
from PIL import Image
import os
import time
from datetime import datetime
import pandas as pd

from face_recognition_module import FaceRecognition
from liveness_detection import LivenessDetector
from database import AttendanceDB

# Page configuration
st.set_page_config(
    page_title="AI Smart Attendance System",
    page_icon="📸",
    layout="wide"
)

# Initialize session state
if 'face_recognition' not in st.session_state:
    st.session_state.face_recognition = FaceRecognition()
    st.session_state.face_recognition.load_known_faces()

if 'liveness_detector' not in st.session_state:
    st.session_state.liveness_detector = LivenessDetector()

if 'db' not in st.session_state:
    st.session_state.db = AttendanceDB()

if 'attendance_marked' not in st.session_state:
    st.session_state.attendance_marked = False

if 'camera_active' not in st.session_state:
    st.session_state.camera_active = False


def main():
    st.title("🎓 AI-Powered Smart Attendance System")
    st.markdown("---")
    
    # Sidebar navigation
    page = st.sidebar.selectbox(
        "Navigate",
        ["🏠 Home", "👤 Register Person", "📸 Mark Attendance", "📊 View Attendance", "👥 Manage Persons"]
    )
    
    if page == "🏠 Home":
        show_home()
    elif page == "👤 Register Person":
        register_person()
    elif page == "📸 Mark Attendance":
        mark_attendance()
    elif page == "📊 View Attendance":
        view_attendance()
    elif page == "👥 Manage Persons":
        manage_persons()


def show_home():
    st.header("Welcome to AI Smart Attendance System")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Total Registered", len(st.session_state.db.get_all_persons()))
    
    with col2:
        today_attendance = st.session_state.db.get_today_attendance()
        st.metric("Today's Attendance", len(today_attendance))
    
    with col3:
        if len(st.session_state.db.get_all_persons()) > 0:
            attendance_rate = (len(today_attendance) / len(st.session_state.db.get_all_persons())) * 100
            st.metric("Attendance Rate", f"{attendance_rate:.1f}%")
        else:
            st.metric("Attendance Rate", "0%")
    
    st.markdown("---")
    
    st.subheader("Features")
    st.markdown("""
    - **Facial Recognition**: Automated face detection and recognition
    - **Liveness Detection**: Prevents spoofing with photos or videos
    - **Real-time Attendance**: Mark attendance instantly via webcam
    - **Attendance Reports**: View and export attendance records
    - **Person Management**: Register and manage persons in the system
    """)
    
    st.subheader("Quick Start")
    st.markdown("""
    1. **Register Person**: Go to "Register Person" and add new individuals to the system
    2. **Mark Attendance**: Use "Mark Attendance" to capture faces and mark attendance
    3. **View Reports**: Check "View Attendance" to see attendance records
    """)


def register_person():
    st.header("👤 Register New Person")
    
    with st.form("register_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            name = st.text_input("Full Name *", placeholder="John Doe")
            person_id = st.text_input("Person ID *", placeholder="EMP001 or STU001")
            email = st.text_input("Email", placeholder="john@example.com")
        
        with col2:
            phone = st.text_input("Phone", placeholder="+1234567890")
            department = st.text_input("Department", placeholder="Engineering")
            uploaded_file = st.file_uploader("Upload Face Photo *", type=['jpg', 'jpeg', 'png'])
        
        submitted = st.form_submit_button("Register Person", use_container_width=True)
        
        if submitted:
            if not name or not person_id or not uploaded_file:
                st.error("Please fill in all required fields (marked with *)")
            else:
                # Save uploaded image temporarily
                temp_path = f"temp_{person_id}.jpg"
                with open(temp_path, "wb") as f:
                    f.write(uploaded_file.getbuffer())
                
                # Register face
                success = st.session_state.face_recognition.register_face(
                    name=person_id,
                    image_path=temp_path
                )
                
                if success:
                    # Add to database
                    db_success = st.session_state.db.add_person(
                        name=name,
                        person_id=person_id,
                        email=email,
                        phone=phone,
                        department=department
                    )
                    
                    if db_success:
                        st.success(f"✅ {name} registered successfully!")
                        # Reload known faces
                        st.session_state.face_recognition.load_known_faces()
                        # Clean up temp file
                        if os.path.exists(temp_path):
                            os.remove(temp_path)
                    else:
                        st.error("Person ID already exists in database!")
                        if os.path.exists(temp_path):
                            os.remove(temp_path)
                else:
                    st.error("❌ Failed to detect face in the image. Please upload a clear face photo.")
                    if os.path.exists(temp_path):
                        os.remove(temp_path)
    
    # Show registered persons
    st.markdown("---")
    st.subheader("Registered Persons")
    persons = st.session_state.db.get_all_persons()
    
    if persons:
        df = pd.DataFrame(persons)
        st.dataframe(df[['name', 'person_id', 'email', 'department']], use_container_width=True)
    else:
        st.info("No persons registered yet.")


def mark_attendance():
    st.header("📸 Mark Attendance")
    st.markdown("**Position yourself in front of the camera and wait for recognition**")
    
    # Camera selection
    camera_option = st.radio("Camera Source", ["Webcam", "CCTV Feed (URL)"], horizontal=True)
    
    if camera_option == "CCTV Feed (URL)":
        cctv_url = st.text_input("CCTV URL", placeholder="rtsp://... or http://...")
        if not cctv_url:
            st.warning("Please enter a CCTV URL")
            return
        video_source = cctv_url
    else:
        video_source = 0
    
    # Start/Stop camera button
    col1, col2, col3 = st.columns([1, 1, 2])
    
    with col1:
        if st.button("🎥 Start Camera", use_container_width=True):
            st.session_state.camera_active = True
            st.session_state.liveness_detector.reset()
            st.session_state.attendance_marked = False
    
    with col2:
        if st.button("⏹️ Stop Camera", use_container_width=True):
            st.session_state.camera_active = False
    
    if st.session_state.camera_active:
        # Initialize recognition counters in session state
        if 'recognition_count' not in st.session_state:
            st.session_state.recognition_count = 0
        if 'liveness_verified' not in st.session_state:
            st.session_state.liveness_verified = False
        if 'recognized_name' not in st.session_state:
            st.session_state.recognized_name = None
        
        # Camera feed
        frame_placeholder = st.empty()
        status_placeholder = st.empty()
        info_placeholder = st.empty()
        
        try:
            # Initialize camera in session state
            if 'video_capture' not in st.session_state:
                st.session_state.video_capture = cv2.VideoCapture(video_source)
                st.session_state.video_capture.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
                st.session_state.video_capture.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
            
            cap = st.session_state.video_capture
            
            if not cap.isOpened():
                st.error("❌ Could not open camera. Please check your camera connection.")
                st.session_state.camera_active = False
                if 'video_capture' in st.session_state:
                    st.session_state.video_capture.release()
                    del st.session_state.video_capture
                return
            
            ret, frame = cap.read()
            if not ret:
                st.warning("⚠️ Could not read frame from camera.")
                time.sleep(0.1)
                st.rerun()
                return
            
            # Flip frame horizontally for mirror effect
            frame = cv2.flip(frame, 1)
            
            # Detect faces
            face_locations = st.session_state.face_recognition.detect_faces(frame)
            
            # Draw rectangle and process each face
            for (top, right, bottom, left) in face_locations:
                # Draw face rectangle
                cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
                
                # Extract face region
                face_region = frame[top:bottom, left:right]
                
                # Encode face
                face_encoding = st.session_state.face_recognition.encode_face_from_frame(face_region)
                
                if face_encoding is not None:
                    # Recognize face
                    name, distance = st.session_state.face_recognition.recognize_face(face_encoding)
                    
                    if name:
                        st.session_state.recognized_name = name
                        # Check liveness
                        is_live, liveness_status = st.session_state.liveness_detector.check_liveness(frame)
                        
                        # Display recognition info
                        cv2.putText(frame, f"Name: {name}", (left, top - 10),
                                  cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
                        cv2.putText(frame, f"Distance: {distance:.2f}", (left, top - 30),
                                  cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
                        
                        # Liveness status
                        if is_live:
                            st.session_state.liveness_verified = True
                            cv2.putText(frame, "LIVE", (right - 60, top - 10),
                                      cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
                            st.session_state.recognition_count += 1
                            
                            # Mark attendance after 5 successful recognitions with liveness
                            if st.session_state.recognition_count >= 5 and not st.session_state.attendance_marked:
                                # Get person details
                                person = st.session_state.db.get_person(name)
                                if person:
                                    success = st.session_state.db.mark_attendance(
                                        person_id=name,
                                        name=person['name']
                                    )
                                    if success:
                                        st.session_state.attendance_marked = True
                                        st.balloons()
                    else:
                        cv2.putText(frame, "Unknown", (left, top - 10),
                                  cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)
            
            # Display frame
            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            frame_placeholder.image(frame_rgb, channels="RGB", use_container_width=True)
            
            # Status information
            with status_placeholder.container():
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Recognition Count", st.session_state.recognition_count)
                with col2:
                    st.metric("Liveness", "✅ Verified" if st.session_state.liveness_verified else "⏳ Checking...")
                with col3:
                    if st.session_state.recognized_name:
                        person = st.session_state.db.get_person(st.session_state.recognized_name)
                        if person:
                            st.metric("Recognized", person['name'])
            
            # Attendance status
            if st.session_state.attendance_marked:
                info_placeholder.success(f"✅ Attendance marked successfully!")
            elif st.session_state.recognized_name and st.session_state.liveness_verified and st.session_state.recognition_count < 5:
                info_placeholder.info(f"⏳ Keep your face steady. Recognition count: {st.session_state.recognition_count}/5")
            
            # Auto-rerun to update frame
            time.sleep(0.1)
            st.rerun()
            
        except Exception as e:
            st.error(f"Error: {e}")
            st.session_state.camera_active = False
            if 'video_capture' in st.session_state:
                try:
                    st.session_state.video_capture.release()
                except:
                    pass
                del st.session_state.video_capture
    else:
        # Clean up camera when stopped
        if 'video_capture' in st.session_state:
            try:
                st.session_state.video_capture.release()
            except:
                pass
            del st.session_state.video_capture
        # Reset recognition state
        if 'recognition_count' in st.session_state:
            del st.session_state.recognition_count
        if 'liveness_verified' in st.session_state:
            del st.session_state.liveness_verified
        if 'recognized_name' in st.session_state:
            del st.session_state.recognized_name


def view_attendance():
    st.header("📊 Attendance Records")
    
    # Filters
    col1, col2, col3 = st.columns(3)
    
    with col1:
        persons = st.session_state.db.get_all_persons()
        person_options = ["All"] + [f"{p['name']} ({p['person_id']})" for p in persons]
        selected_person = st.selectbox("Filter by Person", person_options)
    
    with col2:
        start_date = st.date_input("Start Date", value=None)
    
    with col3:
        end_date = st.date_input("End Date", value=None)
    
    # Get attendance data
    person_id = None
    if selected_person != "All":
        person_id = selected_person.split("(")[1].split(")")[0]
    
    start_date_str = start_date.strftime("%Y-%m-%d") if start_date else None
    end_date_str = end_date.strftime("%Y-%m-%d") if end_date else None
    
    attendance_df = st.session_state.db.get_attendance(
        start_date=start_date_str,
        end_date=end_date_str,
        person_id=person_id
    )
    
    if not attendance_df.empty:
        st.dataframe(attendance_df, use_container_width=True)
        
        # Statistics
        st.markdown("---")
        st.subheader("Statistics")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Records", len(attendance_df))
        
        with col2:
            unique_persons = attendance_df['name'].nunique()
            st.metric("Unique Persons", unique_persons)
        
        with col3:
            if start_date and end_date:
                days = (end_date - start_date).days + 1
                st.metric("Days", days)
        
        with col4:
            if 'date' in attendance_df.columns:
                dates = attendance_df['date'].nunique()
                st.metric("Days with Attendance", dates)
        
        # Export button
        csv = attendance_df.to_csv(index=False)
        st.download_button(
            label="📥 Download CSV",
            data=csv,
            file_name=f"attendance_{datetime.now().strftime('%Y%m%d')}.csv",
            mime="text/csv"
        )
    else:
        st.info("No attendance records found for the selected filters.")


def manage_persons():
    st.header("👥 Manage Registered Persons")
    
    persons = st.session_state.db.get_all_persons()
    
    if persons:
        for person in persons:
            with st.expander(f"👤 {person['name']} ({person['person_id']})"):
                col1, col2 = st.columns([3, 1])
                
                with col1:
                    st.write(f"**Email:** {person['email'] or 'N/A'}")
                    st.write(f"**Phone:** {person['phone'] or 'N/A'}")
                    st.write(f"**Department:** {person['department'] or 'N/A'}")
                    st.write(f"**Registered:** {person['registered_date']}")
                
                with col2:
                    if st.button(f"Delete {person['name']}", key=f"delete_{person['person_id']}"):
                        # Delete from database
                        if st.session_state.db.delete_person(person['person_id']):
                            # Delete face image
                            face_path = f"registered_faces/{person['person_id']}.jpg"
                            if os.path.exists(face_path):
                                os.remove(face_path)
                            
                            # Reload known faces
                            st.session_state.face_recognition.load_known_faces()
                            st.success(f"Deleted {person['name']}")
                            st.rerun()
    else:
        st.info("No persons registered yet.")


if __name__ == "__main__":
    main()

