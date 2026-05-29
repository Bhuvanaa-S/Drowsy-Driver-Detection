import cv2
import numpy as np

class Visualizer:
    def __init__(self):
        self.primary_color = (0, 255, 0) # Green
        self.warning_color = (0, 255, 255) # Yellow
        self.danger_color = (0, 0, 255) # Red
        self.text_color = (255, 255, 255) # White

    def draw_dashboard(self, frame, metrics, status):
        """
        Draw a professional dashboard overlay.
        """
        h, w, _ = frame.shape
        
        # Determine color based on status
        if status == "DROWSY":
            color = self.danger_color
            # Alert box background (pulsing Red effect)
            overlay = frame.copy()
            cv2.rectangle(overlay, (0, 0), (w, h), (0, 0, 150), -1)
            alpha = 0.3
            cv2.addWeighted(overlay, alpha, frame, 1 - alpha, 0, frame)
            
            cv2.rectangle(frame, (0, 0), (w, h), color, 4)
            cv2.putText(frame, "DROWSINESS DETECTED!", (w//2-230, h//2), 
                        cv2.FONT_HERSHEY_DUPLEX, 1.2, color, 3)
        elif status == "WARNING":
            color = self.warning_color
        else:
            color = self.primary_color

        # Header Glassmorphism Effect
        header_rect = (10, 10, 300, 220)
        sub_img = frame[header_rect[1]:header_rect[1]+header_rect[3], header_rect[0]:header_rect[0]+header_rect[2]]
        rect = np.zeros(sub_img.shape, dtype=np.uint8)
        cv2.rectangle(rect, (0, 0), (header_rect[2], header_rect[3]), (20, 20, 20), -1)
        res = cv2.addWeighted(sub_img, 0.5, rect, 0.5, 0)
        frame[header_rect[1]:header_rect[1]+header_rect[3], header_rect[0]:header_rect[0]+header_rect[2]] = res
        cv2.rectangle(frame, (10, 10), (310, 230), color, 2)

        # Draw metrics
        y_offset = 45
        for key, value in metrics.items():
            text = f"{key}: {value}"
            # Custom progress bar for fatigue score if it exists
            if key == "Fatigue %":
                try:
                    score_val = int(value.strip('%'))
                    cv2.rectangle(frame, (25, y_offset+10), (280, y_offset+20), (50, 50, 50), -1)
                    cv2.rectangle(frame, (25, y_offset+10), (25 + int(2.55 * score_val), y_offset+20), color, -1)
                    y_offset += 25
                except: pass
            
            cv2.putText(frame, text, (25, y_offset), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, self.text_color, 1)
            y_offset += 30

        # Status indicator
        cv2.putText(frame, f"STATUS: {status}", (25, 215), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)

        return frame

    def draw_landmarks(self, frame, pts):
        """
        Draw specific facial landmarks (eyes and mouth) to show tracking state.
        pts: np.ndarray of pixel coordinates (N, 2)
        """
        # Indices from EAR/MAR calculators
        left_eye_indices = [362, 385, 387, 263, 373, 380]
        right_eye_indices = [33, 160, 158, 133, 153, 144]
        mouth_indices = [78, 81, 13, 311, 308, 402, 14, 178]

        # Draw Eyes
        for eye_pts_idx in [left_eye_indices, right_eye_indices]:
            eye_pts = pts[eye_pts_idx].astype(np.int32)
            cv2.polylines(frame, [eye_pts], True, self.primary_color, 1)
            for p in eye_pts:
                cv2.circle(frame, tuple(p), 1, self.text_color, -1)

        # Draw Mouth
        mouth_pts = pts[mouth_indices].astype(np.int32)
        cv2.polylines(frame, [mouth_pts], True, self.warning_color, 1)
        
        return frame
