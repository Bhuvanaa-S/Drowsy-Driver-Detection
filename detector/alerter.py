import pygame
import os
from config import ALARM_SOUND_PATH

class Alerter:
    def __init__(self):
        self.sound_loaded = False
        try:
            pygame.mixer.init()
            if os.path.exists(ALARM_SOUND_PATH):
                self.alarm = pygame.mixer.Sound(ALARM_SOUND_PATH)
                self.sound_loaded = True
            else:
                print(f"Alarm sound file not found at {ALARM_SOUND_PATH}")
        except Exception as e:
            print(f"Could not initialize audio: {e}")

        self.is_playing = False

    def trigger_alarm(self):
        if self.sound_loaded and not self.is_playing:
            try:
                self.alarm.play(loops=-1) # Loop until stopped
                self.is_playing = True
            except Exception as e:
                print(f"Error playing sound: {e}")

    def stop_alarm(self):
        if self.sound_loaded and self.is_playing:
            try:
                self.alarm.stop()
                self.is_playing = False
            except Exception as e:
                print(f"Error stopping sound: {e}")
