import os

# Camera Configuration
CAMERA_INDEX = 0

# EAR (Eye Aspect Ratio) Parameters
EAR_THRESHOLD = 0.22  # Below this, eye is considered closed
EAR_CONSEC_FRAMES = 15  # Minimum consecutive frames to trigger an alert

# MAR (Mouth Aspect Ratio) Parameters
MAR_THRESHOLD = 0.6  # Above this, mouth is considered open (yawning)
MAR_CONSEC_FRAMES = 20

# Head Pose Parameters
HEAD_PITCH_THRESHOLD = 15.0  # Angle in degrees for nodding forward
HEAD_TILT_THRESHOLD = 20.0   # Angle in degrees for head tilt

# Fatigue Scoring Weights
WEIGHT_EAR = 0.6
WEIGHT_MAR = 0.2
WEIGHT_HEAD = 0.2

# Alert Thresholds
FATIGUE_NORMAL = 0.3
FATIGUE_WARNING = 0.6
FATIGUE_DROWSY = 0.8

# Asset Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ALARM_SOUND_PATH = os.path.join(BASE_DIR, "assets", "alarm.wav")
LOG_FILE_PATH = os.path.join(BASE_DIR, "logs", "fatigue_logs.csv")

# Ensure directories exist
os.makedirs(os.path.join(BASE_DIR, "assets"), exist_ok=True)
os.makedirs(os.path.join(BASE_DIR, "logs"), exist_ok=True)
