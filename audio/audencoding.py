#!/usr/bin/env python3
# Audio Steganography - Encoder
# Hides secret messages in audio files using LSB (Least Significant Bit) technique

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

def encode_audio(in_wav, message, out_wav):
    """
    Encode a secret message into an audio file using LSB steganography
    """
    try:
        # Open source audio file
        with wave.open(in_wav, 'rb') as song:
            # Get audio parameters
            params = song.getparams()
            frames = song.readframes(song.getnframes())
            
        # Convert to mutable byte array
        frame_bytes = bytearray(frames)
        
        # Prepare message with delimiter
        message += chr(0)  # Null terminator
        message_bits = ''.join(format(ord(char), '08b') for char in message)
        
        # Check capacity
        available_bytes = len(frame_bytes)
        required_bits = len(message_bits)
        
        if required_bits > available_bytes:
            raise ValueError(f"Message too long! Audio can hide {available_bytes} bits, but message needs {required_bits} bits.")
        
        print(f" Encoding stats:")
        print(f"   - Audio duration: {params.nframes / params.framerate:.2f} seconds")
        print(f"   - Audio capacity: {available_bytes} bits ({available_bytes//8} characters)")
        print(f"   - Message length: {len(message)-1} characters ({required_bits} bits)")
        print(f"   - Capacity used: {(required_bits/available_bytes)*100:.2f}%")
        
        # Encode message into audio
        for i in range(len(message_bits)):
            # Modify LSB of each byte
            frame_bytes[i] = (frame_bytes[i] & 0xFE) | int(message_bits[i])
        
        # Save encoded audio
        with wave.open(out_wav, 'wb') as output:
            output.setparams(params)
            output.writeframes(bytes(frame_bytes))
        
        return True
        
    except FileNotFoundError:
        raise FileNotFoundError(f"Audio file '{in_wav}' not found!")
    except Exception as e:
        raise Exception(f"Encoding failed: {str(e)}")

def main():
    print("AUDIO STEGANOGRAPHY - ENCODER")
    print("Hide secret messages inside audio files using LSB technique.")
    print()
    
    # Input audio path
    in_wav = input("Enter cover audio path (default: audio.wav): ").strip()
    if not in_wav:
        in_wav = "audio.wav"
    
    # Check if audio exists
    if not os.path.exists(in_wav):
        print(f"Error: Audio file '{in_wav}' not found!")
        print("Make sure the audio file exists in the current directory.")
        return
    
    # Show audio information
    try:
        info = get_audio_info(in_wav)
        print(f"\n Audio file information:")
        print(f"   - Duration: {info['duration']:.2f} seconds")
        print(f"   - Channels: {info['channels']}")
        print(f"   - Sample rate: {info['frame_rate']} Hz")
        print(f"   - Sample width: {info['sample_width']} bytes")
        print(f"   - Max message capacity: ~{info['capacity_bytes']//8} characters")
    except Exception as e:
        print(f"Error reading audio file: {e}")
        print(f"\n Common issues:")
        print(f"   - File must be in WAV format (not MP3, AAC, etc.)")
        print(f"   - File might be corrupted or not a valid audio file")
        print(f"   - Try converting your audio to WAV format first")
        print(f"\n To convert audio to WAV format:")
        print(f"   - Use online converters or tools like FFmpeg")
        print(f"   - Command: ffmpeg -i input.mp3 output.wav")
        return
    
    # Get secret message
    message = input("\nEnter your secret message to hide: ").strip()
    if not message:
        print("Error: Please enter a non-empty message!")
        return
    
    # Output path
    out_wav = input(" Enter output audio path (default: stego_audio.wav): ").strip()
    if not out_wav:
        out_wav = "stego_audio.wav"
    
    try:
        print(f"\n Encoding message into audio...")
        encode_audio(in_wav, message, out_wav)
        
        print(f"\n SUCCESS!")
        print(f"Secret message hidden in: {out_wav}")
        print(f"Original audio: {in_wav}")
        print(f"Encoded audio: {out_wav}")
        print(f"\n Tips:")
        print(f"   - The encoded audio sounds identical to the original")
        print(f"   - Use the decoder to extract the hidden message")
        print(f"   - Keep the encoded audio file safe!")
        
    except Exception as e:
        print(f"\nError: {str(e)}")
        print(f"Please check your inputs and try again.")
    

if __name__ == "__main__":
    main()
