import cv2
import numpy as np

class HeadPoseDetector:
    def __init__(self, img_w, img_h):
        self.img_w = img_w
        self.img_h = img_h
        
        # 3D model points (generic facial features)
        self.model_points = np.array([
            (0.0, 0.0, 0.0),             # Nose tip
            (0.0, -330.0, -65.0),        # Chin
            (-225.0, 170.0, -135.0),     # Left eye left corner
            (225.0, 170.0, -135.0),      # Right eye right corner
            (-150.0, -150.0, -125.0),    # Left Mouth corner
            (150.0, -150.0, -125.0)      # Right mouth corner
        ])

        # Camera matrix
        focal_length = img_w
        center = (img_w / 2, img_h / 2)
        self.camera_matrix = np.array(
            [[focal_length, 0, center[0]],
             [0, focal_length, center[1]],
             [0, 0, 1]], dtype="double"
        )
        self.dist_coeffs = np.zeros((4, 1)) # Assuming no lens distortion

    def get_head_angles(self, landmark_points: np.ndarray):
        """
        Estimate head orientation (pitch, yaw, roll) using solvePnP.
        """
        # 2D image points from MediaPipe FaceMesh
        # Indices: nose(1), chin(152), left_eye(33), right_eye(263), left_mouth(61), right_mouth(291)
        image_points = np.array([
            landmark_points[1],    # Nose tip
            landmark_points[152],  # Chin
            landmark_points[33],   # Left eye left corner
            landmark_points[263],  # Right eye right corner
            landmark_points[61],   # Left mouth corner
            landmark_points[291]   # Right mouth corner
        ], dtype="double")

        success, rotation_vector, translation_vector = cv2.solvePnP(
            self.model_points, image_points, self.camera_matrix, self.dist_coeffs, flags=cv2.SOLVEPNP_ITERATIVE
        )

        # Get rotation matrix
        rmat, _ = cv2.Rodrigues(rotation_vector)
        
        # Get angles
        angles, _, _, _, _, _, _ = cv2.decomposeProjectionMatrix(np.hstack((rmat, translation_vector)))
        
        pitch, yaw, roll = angles[0, 0], angles[1, 0], angles[2, 0]
        
        return pitch, yaw, roll
