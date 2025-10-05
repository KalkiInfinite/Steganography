#!/usr/bin/env python3
# Create a simple test WAV file for steganography testing

import wave
import struct
import math

def create_test_wav(filename, duration=5, frequency=440, sample_rate=44100):
    """Create a simple sine wave WAV file for testing"""
    
    # Calculate number of frames
    num_frames = int(duration * sample_rate)
    
    # Create wave file
    with wave.open(filename, 'wb') as wav_file:
        # Set parameters
        wav_file.setnchannels(1)  # Mono
        wav_file.setsampwidth(2)  # 2 bytes per sample (16-bit)
        wav_file.setframerate(sample_rate)
        
        # Generate sine wave data
        for i in range(num_frames):
            # Calculate sine wave value
            value = int(32767 * math.sin(2 * math.pi * frequency * i / sample_rate))
            # Pack as 16-bit signed integer
            data = struct.pack('<h', value)
            wav_file.writeframes(data)
    
    print(f" Created test WAV file: {filename}")
    print(f"   - Duration: {duration} seconds")
    print(f"   - Sample rate: {sample_rate} Hz")
    print(f"   - Frequency: {frequency} Hz")
    print(f"   - Format: 16-bit mono WAV")

if __name__ == "__main__":
    create_test_wav("test_audio.wav", duration=10)
