"""
Liveness Detection Module
Implements eye blink detection and head movement to prevent spoofing
"""
import cv2
import mediapipe as mp
import numpy as np
from typing import Tuple, List
from collections import deque


class LivenessDetector:
    def __init__(self):
        self.mp_face_mesh = mp.solutions.face_mesh
        self.face_mesh = self.mp_face_mesh.FaceMesh(
            max_num_faces=1,
            refine_landmarks=True,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )
        
        # Eye landmarks (MediaPipe face mesh)
        self.LEFT_EYE_INDICES = [33, 7, 163, 144, 145, 153, 154, 155, 133, 173, 157, 158, 159, 160, 161, 246]
        self.RIGHT_EYE_INDICES = [362, 382, 381, 380, 374, 373, 390, 249, 263, 466, 388, 387, 386, 385, 384, 398]
        
        # Blink detection parameters
        self.EAR_THRESHOLD = 0.25  # Eye Aspect Ratio threshold
        self.EAR_CONSECUTIVE_FRAMES = 3  # Frames for blink detection
        self.blink_counter = 0
        self.blink_total = 0
        self.ear_history = deque(maxlen=10)
        
        # Head movement detection
        self.head_positions = deque(maxlen=30)
        self.movement_threshold = 0.02
        
    def calculate_ear(self, landmarks, eye_indices) -> float:
        """Calculate Eye Aspect Ratio (EAR)"""
        try:
            # Get eye landmark coordinates
            eye_points = np.array([(landmarks.landmark[i].x, landmarks.landmark[i].y) 
                                  for i in eye_indices])
            
            # Calculate distances
            # Vertical distances
            v1 = np.linalg.norm(eye_points[1] - eye_points[5])
            v2 = np.linalg.norm(eye_points[2] - eye_points[4])
            
            # Horizontal distance
            h = np.linalg.norm(eye_points[0] - eye_points[3])
            
            # Calculate EAR
            ear = (v1 + v2) / (2.0 * h)
            return ear
        except:
            return 0.0
    
    def detect_blink(self, frame: np.ndarray) -> Tuple[bool, float]:
        """
        Detect eye blink in the frame
        Returns: (is_blinking, ear_value)
        """
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.face_mesh.process(rgb_frame)
        
        if not results.multi_face_landmarks:
            return False, 0.0
        
        face_landmarks = results.multi_face_landmarks[0]
        
        # Calculate EAR for both eyes
        left_ear = self.calculate_ear(face_landmarks, self.LEFT_EYE_INDICES)
        right_ear = self.calculate_ear(face_landmarks, self.RIGHT_EYE_INDICES)
        ear = (left_ear + right_ear) / 2.0
        
        self.ear_history.append(ear)
        
        # Detect blink
        if ear < self.EAR_THRESHOLD:
            self.blink_counter += 1
        else:
            if self.blink_counter >= self.EAR_CONSECUTIVE_FRAMES:
                self.blink_total += 1
            self.blink_counter = 0
        
        is_blinking = self.blink_counter >= self.EAR_CONSECUTIVE_FRAMES
        return is_blinking, ear
    
    def detect_head_movement(self, frame: np.ndarray) -> Tuple[bool, float]:
        """
        Detect head movement by tracking nose position
        Returns: (has_movement, movement_amount)
        """
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.face_mesh.process(rgb_frame)
        
        if not results.multi_face_landmarks:
            return False, 0.0
        
        face_landmarks = results.multi_face_landmarks[0]
        
        # Get nose tip position (landmark 1)
        nose_tip = face_landmarks.landmark[1]
        position = np.array([nose_tip.x, nose_tip.y])
        
        self.head_positions.append(position)
        
        if len(self.head_positions) < 2:
            return False, 0.0
        
        # Calculate movement
        positions_array = np.array(self.head_positions)
        movement = np.std(positions_array, axis=0)
        movement_amount = np.mean(movement)
        
        has_movement = movement_amount > self.movement_threshold
        return has_movement, movement_amount
    
    def check_liveness(self, frame: np.ndarray) -> Tuple[bool, dict]:
        """
        Comprehensive liveness check
        Returns: (is_live, status_dict)
        """
        is_blinking, ear = self.detect_blink(frame)
        has_movement, movement = self.detect_head_movement(frame)
        
        # Liveness criteria: need at least one blink or head movement
        is_live = (self.blink_total > 0) or (has_movement and movement > self.movement_threshold * 1.5)
        
        status = {
            'is_live': is_live,
            'blink_count': self.blink_total,
            'is_blinking': is_blinking,
            'ear': ear,
            'has_movement': has_movement,
            'movement': movement
        }
        
        return is_live, status
    
    def reset(self):
        """Reset detection counters"""
        self.blink_counter = 0
        self.blink_total = 0
        self.ear_history.clear()
        self.head_positions.clear()

