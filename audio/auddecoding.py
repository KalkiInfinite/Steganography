#!/usr/bin/env python3
# Audio Steganography - Decoder
# Extracts secret messages from audio files using LSB (Least Significant Bit) technique

import wave
import os
import sys

def get_audio_info(wav_path):
    """Get information about the audio file"""
    try:
        with wave.open(wav_path, 'rb') as audio:
            params = audio.getparams()
            return {
                'channels': params.nchannels,
                'sample_width': params.sampwidth,
                'frame_rate': params.framerate,
                'frames': params.nframes,
                'duration': params.nframes / params.framerate,
                'capacity_bytes': params.nframes * params.nchannels * params.sampwidth
            }
    except wave.Error as e:
        raise Exception(f"Invalid WAV file format: {str(e)}")
    except Exception as e:
        raise Exception(f"Error reading audio file: {str(e)}")

def decode_audio(wav_path):
    """
    Decode a secret message from an audio file using LSB steganography
    """
    try:
        # Open encoded audio file
        with wave.open(wav_path, 'rb') as song:
            # Get audio parameters
            params = song.getparams()
            frames = song.readframes(song.getnframes())
        
        # Convert to byte array
        frame_bytes = bytearray(frames)
        
        print(f"Decoding stats:")
        print(f"   - Audio duration: {params.nframes / params.framerate:.2f} seconds")
        print(f"   - Audio size: {len(frame_bytes)} bytes")
        print(f"   - Scanning for hidden message...")
        
        # Extract LSB from each byte
        bits = []
        for i in range(len(frame_bytes)):
            bits.append(str(frame_bytes[i] & 1))  # Get LSB
        
        # Convert bits to characters
        message = ""
        chars_processed = 0
        
        for i in range(0, len(bits), 8):
            byte_bits = bits[i:i + 8]
            if len(byte_bits) == 8:
                char_code = int(''.join(byte_bits), 2)
                
                if char_code == 0:  # Null terminator - end of message
                    break
                elif 32 <= char_code <= 126:  # Printable ASCII characters
                    message += chr(char_code)
                    chars_processed += 1
                elif char_code in [10, 9, 13]:  # Special characters (newline, tab, carriage return)
                    message += chr(char_code)
                    chars_processed += 1
                else:
                    # Stop at first non-printable character (likely end of message or noise)
                    break
                
                # Safety limit to prevent infinite extraction
                if chars_processed > 10000:  # Reasonable message length limit
                    break
        
        return message
        
    except FileNotFoundError:
        raise FileNotFoundError(f"Audio file '{wav_path}' not found!")
    except Exception as e:
        raise Exception(f"Decoding failed: {str(e)}")

def main():
    print("AUDIO STEGANOGRAPHY - DECODER")
    print("Extract secret messages hidden in audio files using LSB technique.")
    print()
    
    # Input audio path
    wav_path = input(" Enter encoded audio path (default: stego_audio.wav): ").strip()
    if not wav_path:
        wav_path = "stego_audio.wav"
    
    # Check if audio exists
    if not os.path.exists(wav_path):
        print(f" Error: Audio file '{wav_path}' not found!")
        print(" Make sure the encoded audio file exists in the current directory.")
        return
    
    # Show audio information
    try:
        info = get_audio_info(wav_path)
        print(f"\n Audio file information:")
        print(f"   - Duration: {info['duration']:.2f} seconds")
        print(f"   - Channels: {info['channels']}")
        print(f"   - Sample rate: {info['frame_rate']} Hz")
        print(f"   - Sample width: {info['sample_width']} bytes")
    except Exception as e:
        print(f" Error reading audio file: {e}")
        print(f"\n Common issues:")
        print(f"   - File must be in WAV format (not MP3, AAC, etc.)")
        print(f"   - File might be corrupted or not a valid audio file")
        print(f"   - Try converting your audio to WAV format first")
        print(f"\n To convert audio to WAV format:")
        print(f"   - Use online converters or tools like FFmpeg")
        print(f"   - Command: ffmpeg -i input.mp3 output.wav")
        return
    
    try:
        print(f"\n Extracting hidden message from audio...")
        message = decode_audio(wav_path)
        
        if message:
            print(f"\n SUCCESS! Hidden message found:")
            print(f" Secret Message: '{message}'")
            print(f" Message length: {len(message)} characters")
        else:
            print(f"\n No hidden message found in the audio.")
            print(f" This audio might not contain a hidden message,")
            print(f"    or it wasn't encoded with this steganography method.")
        
    except Exception as e:
        print(f"\n Error: {str(e)}")
        print(f" Please check your input and try again.")
    

if __name__ == "__main__":
    main()
