from scipy.spatial import distance as dist
import numpy as np

class EARCalculator:
    # MediaPipe indices for left and right eyes
    LEFT_EYE_INDICES = [362, 385, 387, 263, 373, 380]
    RIGHT_EYE_INDICES = [33, 160, 158, 133, 153, 144]

    def calculate_ear(self, eye_points: np.ndarray) -> float:
        """
        Calculate Eye Aspect Ratio (EAR).
        Formula: (|p2-p6| + |p3-p5|) / (2 * |p1-p4|)
        """
        # Vertical distances
        v1 = dist.euclidean(eye_points[1], eye_points[5])
        v2 = dist.euclidean(eye_points[2], eye_points[4])
        
        # Horizontal distance
        h = dist.euclidean(eye_points[0], eye_points[3])
        
        ear = (v1 + v2) / (2.0 * h)
        return ear

    def get_avg_ear(self, landmark_points: np.ndarray) -> float:
        """
        Calculates average EAR for both eyes.
        """
        left_eye = landmark_points[self.LEFT_EYE_INDICES]
        right_eye = landmark_points[self.RIGHT_EYE_INDICES]
        
        left_ear = self.calculate_ear(left_eye)
        right_ear = self.calculate_ear(right_eye)
        
        return (left_ear + right_ear) / 2.0
