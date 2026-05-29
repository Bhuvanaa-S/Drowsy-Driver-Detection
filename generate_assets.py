import numpy as np
import wave
import struct
import os

def generate_beep(filename, duration=1.0, frequency=440, volume=0.5, sample_rate=44100):
    """
    Generate a simple sine wave beep and save as .wav
    """
    # Create the directory if it doesn't exist
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    
    # Calculate number of samples
    num_samples = int(duration * sample_rate)
    
    # Generate sine wave
    t = np.linspace(0, duration, num_samples, False)
    sine_wave = np.sin(2 * np.pi * frequency * t)
    
    # Scale to volume and convert to 16-bit PCM
    audio_data = (sine_wave * volume * 32767).astype(np.int16)
    
    # Write to WAV file
    with wave.open(filename, 'w') as wav_file:
        wav_file.setnchannels(1) # Mono
        wav_file.setsampwidth(2) # 2 bytes per sample
        wav_file.setframerate(sample_rate)
        
        for sample in audio_data:
            wav_file.writeframesraw(struct.pack('<h', sample))

if __name__ == "__main__":
    target = os.path.join(os.path.dirname(__file__), "assets", "alarm.wav")
    generate_beep(target)
    print(f"Generated alarm sound at {target}")
