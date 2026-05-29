from scipy.spatial import distance as dist
import numpy as np

class MARCalculator:
    # MediaPipe indices for internal mouth (yawn detection)
    # Using specific landmarks for vertical and horizontal distance
    MOUTH_INDICES = [78, 81, 13, 311, 308, 402, 14, 178]
    # Indices map: 78: left, 308: right, 13/14: mid-top/bottom
    
    def calculate_mar(self, landmark_points: np.ndarray) -> float:
        """
        Calculate Mouth Aspect Ratio (MAR).
        Using vertical distances between upper and lower lips and horizontal distance.
        """
        p81, p178 = landmark_points[81], landmark_points[178]
        p13, p14 = landmark_points[13], landmark_points[14]
        p311, p402 = landmark_points[311], landmark_points[402]
        p78, p308 = landmark_points[78], landmark_points[308]

        # Vertical distances
        v1 = dist.euclidean(p81, p178)
        v2 = dist.euclidean(p13, p14)
        v3 = dist.euclidean(p311, p402)
        
        # Horizontal distance
        h = dist.euclidean(p78, p308)
        
        mar = (v1 + v2 + v3) / (3.0 * h)
        return mar
