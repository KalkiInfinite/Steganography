#!/usr/bin/env python3
# Image Steganography - Encoder
# Hides secret messages in image pixels using LSB (Least Significant Bit) technique

import os
import sys

try:
    from PIL import Image
except ImportError:
    print(" Error: PIL (Pillow) library not found!")
    print(" Install it with: pip install Pillow")
    sys.exit(1)

def encode_image(img_path, msg, out_path):
    """
    Encode a secret message into an image using LSB steganography
    """
    try:
        # Open and validate image
        img = Image.open(img_path)
        encoded = img.copy()
        width, height = img.size
        
        # Convert to RGB if necessary
        if img.mode != 'RGB':
            img = img.convert('RGB')
            encoded = img.copy()
        
        # Prepare message with delimiter
        msg += chr(0)  # Null terminator to mark end of message
        bin_msg = ''.join(format(ord(char), '08b') for char in msg)
        
        # Check if image can hold the message
        max_capacity = width * height * 3  # 3 bits per pixel (R, G, B)
        if len(bin_msg) > max_capacity:
            raise ValueError(f"Message too long! Image can hold {max_capacity} bits, but message needs {len(bin_msg)} bits.")
        
        print(f"Encoding stats:")
        print(f"   - Image size: {width}x{height} pixels")
        print(f"   - Image capacity: {max_capacity} bits ({max_capacity//8} characters)")
        print(f"   - Message length: {len(msg)-1} characters ({len(bin_msg)} bits)")
        print(f"   - Capacity used: {(len(bin_msg)/max_capacity)*100:.2f}%")
        
        # Encode message into image
        data_index = 0
        message_embedded = False
        
        for y in range(height):  # Row by row processing is more efficient
            if message_embedded:
                break
            for x in range(width):
                if data_index >= len(bin_msg):
                    message_embedded = True
                    break
                    
                pixel = list(img.getpixel((x, y)))
                
                # Modify LSB of R, G, B channels
                for channel in range(3):  # RGB channels
                    if data_index < len(bin_msg):
                        # Clear LSB and set it to message bit
                        pixel[channel] = (pixel[channel] & 0xFE) | int(bin_msg[data_index])
                        data_index += 1
                
                encoded.putpixel((x, y), tuple(pixel))
        
        # Save encoded image
        encoded.save(out_path)
        return True
        
    except FileNotFoundError:
        raise FileNotFoundError(f"Image file '{img_path}' not found!")
    except Exception as e:
        raise Exception(f"Encoding failed: {str(e)}")

def main():
    print("IMAGE STEGANOGRAPHY - ENCODER")
    print("Hide secret messages inside image files using LSB technique.")
    print()
    
    # Input image path
    img_path = input("Enter cover image path (default: cover_image.jpg): ").strip()
    if not img_path:
        img_path = "cover_image.jpg"
    
    # Check if image exists
    if not os.path.exists(img_path):
        print(f" Error: Image file '{img_path}' not found!")
        print(" Make sure the image file exists in the current directory.")
        return
    
    # Get secret message
    msg = input(" Enter your secret message to hide: ").strip()
    if not msg:
        print(" Error: Please enter a non-empty message!")
        return
    
    # Output path
    out_path = input("Enter output image path (default: stego_image.png): ").strip()
    if not out_path:
        out_path = "stego_image.png"
    
    try:
        print(f"\nEncoding message into image...")
        encode_image(img_path, msg, out_path)
        
        print(f"\nSUCCESS!")
        print(f"Secret message hidden in: {out_path}")
        print(f"Original image: {img_path}")
        print(f"Encoded image: {out_path}")
        print(f"\n Tips:")
        print(f"   - The encoded image looks identical to the original")
        print(f"   - Use the decoder to extract the hidden message")
        print(f"   - Keep the encoded image safe!")
        
    except Exception as e:
        print(f"\n Error: {str(e)}")
        print(f" Please check your inputs and try again.")

if __name__ == "__main__":
    main()
