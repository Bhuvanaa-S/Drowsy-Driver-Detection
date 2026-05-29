import time
from config import *

class FatigueAnalyzer:
    def __init__(self):
        self.eye_closed_frames = 0
        self.yawn_count = 0
        self.yawn_start_time = None
        self.is_yawning = False
        
        self.fatigue_score = 0.0
        self.status = "Normal"
        
    def update(self, ear: float, mar: float, pitch: float):
        """
        Update analysis based on newest metrics.
        """
        # 1. Eye Closure Analysis
        if ear < EAR_THRESHOLD:
            self.eye_closed_frames += 1
        else:
            self.eye_closed_frames = 0

        # 2. Yawn Detection
        if mar > MAR_THRESHOLD:
            if not self.is_yawning:
                self.is_yawning = True
                self.yawn_count += 1
        else:
            self.is_yawning = False

        # 3. Head Nodding Analysis (Pitch > Threshold means looking down)
        head_nodding = 1.0 if abs(pitch) > HEAD_PITCH_THRESHOLD else 0.0

        # Calculate Fatigue Score (0.0 to 1.0)
        # Eye closure is heavily weighted
        eye_score = min(1.0, self.eye_closed_frames / EAR_CONSEC_FRAMES)
        
        # Combine metrics
        self.fatigue_score = (
            eye_score * WEIGHT_EAR + 
            (1.0 if self.is_yawning else 0.0) * WEIGHT_MAR + 
            head_nodding * WEIGHT_HEAD
        )

        # Update Status
        if self.fatigue_score >= FATIGUE_DROWSY or self.eye_closed_frames >= EAR_CONSEC_FRAMES:
            self.status = "DROWSY"
        elif self.fatigue_score >= FATIGUE_WARNING:
            self.status = "WARNING"
        else:
            self.status = "Normal"

        return self.status, self.fatigue_score
