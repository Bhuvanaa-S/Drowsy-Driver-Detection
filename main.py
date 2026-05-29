import cv2
import time
import numpy as np
from config import *
from detector.landmarks import FaceLandmarkDetector
from detector.ear import EARCalculator
from detector.mar import MARCalculator
from detector.head_pose import HeadPoseDetector
from detector.fatigue_analyzer import FatigueAnalyzer
from detector.alerter import Alerter
from utils.logger import Logger
from utils.drawing import Visualizer

def main():
    # Initialize components
    cap = cv2.VideoCapture(CAMERA_INDEX)
    if not cap.isOpened():
        print("Error: Could not open webcam.")
        return

    landmark_detector = FaceLandmarkDetector()
    ear_calc = EARCalculator()
    mar_calc = MARCalculator()
    analyzer = FatigueAnalyzer()
    alerter = Alerter()
    logger = Logger()
    visualizer = Visualizer()
    
    # Ensure Assets exist
    if not os.path.exists(ALARM_SOUND_PATH):
        print("Alarm sound missing. Generating...")
        try:
            from generate_assets import generate_beep
            generate_beep(ALARM_SOUND_PATH)
        except Exception as e:
            print(f"Failed to generate alarm sound: {e}")

    # Needs width/height for head pose
    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    head_pose_detector = HeadPoseDetector(w, h)

    fps_last_time = time.time()
    fps = 0

    print("Drowsy Driver Detection System Started.")
    print("Press 'Q' to quit.")

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                break

            # Flip for mirror effect
            frame = cv2.flip(frame, 1)
            
            # Get landmarks
            landmarks = landmark_detector.get_landmarks(frame)
            
            status = "Normal"
            current_metrics = {"FPS": int(fps)}

            if landmarks:
                # Convert to pixel coordinates
                pts = landmark_detector.get_landmark_points(landmarks, w, h)
                
                # Calculate EAR, MAR, Head Pose
                ear = ear_calc.get_avg_ear(pts)
                mar = mar_calc.calculate_mar(pts)
                pitch, yaw, roll = head_pose_detector.get_head_angles(pts)
                
                # Analyze fatigue
                status, score = analyzer.update(ear, mar, pitch)
                
                # Alert logic
                if status == "DROWSY":
                    alerter.trigger_alarm()
                else:
                    alerter.stop_alarm()
                
                # Log data
                logger.log(ear, mar, pitch, status, score)
                
                # Draw tracked features
                frame = visualizer.draw_landmarks(frame, pts)

                # Prepare dashboard metrics
                current_metrics.update({
                    "EAR": f"{ear:.3f}",
                    "MAR": f"{mar:.3f}",
                    "Pitch": f"{int(pitch)} deg",
                    "Yaw": f"{int(yaw)} deg",
                    "Yawn Count": analyzer.yawn_count,
                    "Fatigue %": f"{int(score*100)}%"
                })

            # Draw UI
            frame = visualizer.draw_dashboard(frame, current_metrics, status)

            # Calculate FPS
            current_time = time.time()
            fps = 1.0 / (current_time - fps_last_time)
            fps_last_time = current_time

            # Display frame
            cv2.imshow("Drowsy Driver Detection System", frame)

            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
    finally:
        # Cleanup
        print("Shutting down...")
        alerter.stop_alarm()
        logger.close()
        cap.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
