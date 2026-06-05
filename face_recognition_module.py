"""
Face Recognition Module
Handles face encoding, detection, and matching using face_recognition library
"""
import face_recognition
import cv2
import numpy as np
from typing import List, Tuple, Optional
import os


class FaceRecognition:
    def __init__(self):
        self.known_face_encodings = []
        self.known_face_names = []
        self.tolerance = 0.6  # Lower is more strict
        
    def load_known_faces(self, faces_dir: str = "registered_faces"):
        """Load all known face encodings from the registered_faces directory"""
        self.known_face_encodings = []
        self.known_face_names = []
        
        if not os.path.exists(faces_dir):
            os.makedirs(faces_dir)
            return
        
        for filename in os.listdir(faces_dir):
            if filename.endswith(('.jpg', '.jpeg', '.png')):
                # Extract name from filename (format: name_id.jpg)
                name = os.path.splitext(filename)[0]
                image_path = os.path.join(faces_dir, filename)
                
                # Load and encode the face
                image = face_recognition.load_image_file(image_path)
                encodings = face_recognition.face_encodings(image)
                
                if len(encodings) > 0:
                    self.known_face_encodings.append(encodings[0])
                    self.known_face_names.append(name)
        
        print(f"Loaded {len(self.known_face_names)} known faces")
    
    def encode_face(self, image_path: str) -> Optional[np.ndarray]:
        """Encode a face from an image file"""
        try:
            image = face_recognition.load_image_file(image_path)
            encodings = face_recognition.face_encodings(image)
            
            if len(encodings) > 0:
                return encodings[0]
            return None
        except Exception as e:
            print(f"Error encoding face: {e}")
            return None
    
    def encode_face_from_frame(self, frame: np.ndarray) -> Optional[np.ndarray]:
        """Encode a face from a video frame (BGR format)"""
        try:
            # Convert BGR to RGB
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            encodings = face_recognition.face_encodings(rgb_frame)
            
            if len(encodings) > 0:
                return encodings[0]
            return None
        except Exception as e:
            print(f"Error encoding face from frame: {e}")
            return None
    
    def detect_faces(self, frame: np.ndarray) -> List[Tuple[int, int, int, int]]:
        """Detect face locations in a frame"""
        try:
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            face_locations = face_recognition.face_locations(rgb_frame)
            return face_locations
        except Exception as e:
            print(f"Error detecting faces: {e}")
            return []
    
    def recognize_face(self, face_encoding: np.ndarray) -> Tuple[Optional[str], float]:
        """
        Recognize a face by comparing with known faces
        Returns: (name, distance) or (None, distance) if not found
        """
        if len(self.known_face_encodings) == 0:
            return None, float('inf')
        
        # Calculate face distances
        face_distances = face_recognition.face_distance(
            self.known_face_encodings, 
            face_encoding
        )
        
        # Find the best match
        best_match_index = np.argmin(face_distances)
        best_distance = face_distances[best_match_index]
        
        # Check if the distance is within tolerance
        if best_distance <= self.tolerance:
            name = self.known_face_names[best_match_index]
            return name, best_distance
        
        return None, best_distance
    
    def register_face(self, name: str, image_path: str, faces_dir: str = "registered_faces") -> bool:
        """Register a new face by saving the image"""
        try:
            if not os.path.exists(faces_dir):
                os.makedirs(faces_dir)
            
            # Encode the face to verify it's valid
            encoding = self.encode_face(image_path)
            if encoding is None:
                return False
            
            # Save the image with name as filename
            filename = f"{name}.jpg"
            filepath = os.path.join(faces_dir, filename)
            
            # Copy the image
            import shutil
            shutil.copy(image_path, filepath)
            
            # Reload known faces
            self.load_known_faces(faces_dir)
            
            return True
        except Exception as e:
            print(f"Error registering face: {e}")
            return False

