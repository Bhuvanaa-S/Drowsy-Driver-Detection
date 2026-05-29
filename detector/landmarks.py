import cv2
import mediapipe as mp
import numpy as np
from typing import List, Optional

class FaceLandmarkDetector:
    def __init__(self, static_image_mode=False, max_num_faces=1, min_detection_confidence=0.5, min_tracking_confidence=0.5):
        self.mp_face_mesh = mp.solutions.face_mesh
        self.face_mesh = self.mp_face_mesh.FaceMesh(
            static_image_mode=static_image_mode,
            max_num_faces=max_num_faces,
            refine_landmarks=True,
            min_detection_confidence=min_detection_confidence,
            min_tracking_confidence=min_tracking_confidence
        )
        self.mp_drawing = mp.solutions.drawing_utils
        self.drawing_spec = self.mp_drawing.DrawingSpec(thickness=1, circle_radius=1)

    def get_landmarks(self, frame: np.ndarray):
        """
        Process frame and return landmarks if detected.
        """
        # Convert BGR to RGB
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.face_mesh.process(rgb_frame)
        
        if results.multi_face_landmarks:
            return results.multi_face_landmarks[0]
        return None

    @staticmethod
    def get_landmark_points(landmarks, img_w: int, img_h: int) -> np.ndarray:
        """
        Convert MediaPipe landmarks to pixel coordinates.
        """
        points = []
        for landmark in landmarks.landmark:
            points.append([int(landmark.x * img_w), int(landmark.y * img_h)])
        return np.array(points)
