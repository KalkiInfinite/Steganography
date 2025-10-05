#!/usr/bin/env python3
# Image Steganography - Decoder
# Extracts secret messages from image pixels using LSB (Least Significant Bit) technique

import os
import sys

try:
    from PIL import Image
except ImportError:
    print(" Error: PIL (Pillow) library not found!")
    print(" Install it with: pip install Pillow")
    sys.exit(1)

def decode_image(img_path):
    """
    Decode a secret message from an image using LSB steganography
    """
    try:
        # Open and validate image
        img = Image.open(img_path)
        width, height = img.size
        
        # Convert to RGB if necessary
        if img.mode != 'RGB':
            img = img.convert('RGB')
        
        print(f"Decoding stats:")
        print(f"   - Image size: {width}x{height} pixels")
        print(f"   - Scanning for hidden message...")
        
        # Extract bits from image
        binary_data = ""
        
        for y in range(height):
            for x in range(width):
                pixel = img.getpixel((x, y))
                
                # Extract LSB from R, G, B channels
                for channel in range(3):  # RGB channels
                    binary_data += str(pixel[channel] & 1)  # Get LSB
        
        # Convert binary to characters
        message = ""
        for i in range(0, len(binary_data), 8):
            byte = binary_data[i:i+8]
            if len(byte) == 8:
                char_code = int(byte, 2)
                if char_code == 0:  # Null terminator - end of message
                    break
                if 32 <= char_code <= 126:  # Printable ASCII characters
                    message += chr(char_code)
                else:
                    # Handle non-printable characters
                    if char_code == 10:  # Newline
                        message += '\n'
                    elif char_code == 9:  # Tab
                        message += '\t'
                    else:
                        # Stop at first non-printable character (likely noise)
                        break
        
        return message
        
    except FileNotFoundError:
        raise FileNotFoundError(f"Image file '{img_path}' not found!")
    except Exception as e:
        raise Exception(f"Decoding failed: {str(e)}")

def main():
    print("IMAGE STEGANOGRAPHY - DECODER")
    print("Extract secret messages hidden in image files using LSB technique.")
    print()
    
    # Input image path
    img_path = input("Enter encoded image path (default: stego_image.png): ").strip()
    if not img_path:
        img_path = "stego_image.png"
    
    # Check if image exists
    if not os.path.exists(img_path):
        print(f" Error: Image file '{img_path}' not found!")
        print(" Make sure the encoded image file exists in the current directory.")
        return
    
    try:
        print(f"\n Extracting hidden message from image...")
        message = decode_image(img_path)
        
        if message:
            print(f"\n SUCCESS! Hidden message found:")
            print(f"Secret Message: '{message}'")
            print(f"Message length: {len(message)} characters")
        else:
            print(f"\n No hidden message found in the image.")
            print(f"This image might not contain a hidden message,")
            print(f"or it wasn't encoded with this steganography method.")
        
    except Exception as e:
        print(f"\n Error: {str(e)}")
        print(f"Please check your input and try again.")
    


if __name__ == "__main__":
    main()
