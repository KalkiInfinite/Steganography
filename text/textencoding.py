# Encoding text with zero-width spaces for steganography

def encode_text(secret):
    zw_space = '\u200b'  # Unicode zero-width space
    zw_non_joiner = '\u200c'  # Unicode zero-width non-joiner (represents '0')
    # Convert message to binary
    bin_msg = ''.join(format(ord(c), '08b') for c in secret)
    # For each binary digit: zero-width space for '1', zero-width non-joiner for '0'
    stego = ''.join(zw_space if bit == '1' else zw_non_joiner for bit in bin_msg)
    return stego

def main():
    print("TEXT STEGANOGRAPHY WITH ZERO-WIDTH SPACES")
    print("This program hides your secret message using invisible Unicode characters.")
    print("The output will look empty, but it contains your encoded message!")
    print()
    
    # Get user input with clear prompt
    message = input(" Enter your secret message to hide: ").strip()
    
    if not message:
        print("Error: Please enter a non-empty message!")
        return
    
    print(f"\n Original message: '{message}'")
    
    # Encode the message
    hidden = encode_text(message)
    
    print(f" Message stats:")
    print(f"   - Original length: {len(message)} characters")
    print(f"   - Encoded length: {len(hidden)} zero-width characters")
    print(f"   - Binary representation: {''.join(format(ord(c), '08b') for c in message)}")
    
    print(f"\n Encoded message (technical view): {repr(hidden)}")
    # Save to file for reliable copying
    filename = "encoded_message.txt"
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(hidden)
        
        print(f"\n ENCODED MESSAGE SAVED TO FILE:")
        print(f"   - File: {filename}")
        print(f"   - Contains: {len(hidden)} invisible characters")
        
        print(f"\n COPY INSTRUCTIONS:")
        print(f"   1. Open the file '{filename}' in a text editor")
        print(f"   2. Select ALL content (Ctrl+A / Cmd+A)")
        print(f"   3. Copy it (Ctrl+C / Cmd+C)")
        print(f"   4. Use the copied content in the decoder")
        
        print(f"\n🎯 ALTERNATIVE - Terminal Copy (may not work reliably):")
        print("=" * 30)
        print(hidden)
        print("=" * 30)
        print(f"    Note: Copy the line above carefully - it contains invisible characters!")
        
    except Exception as e:
        print(f"\n Error saving file: {e}")
        print(f" FALLBACK - Copy from terminal:")
        print("=" * 30)
        print(hidden)
        print("=" * 30)
    print("=" * 50)

if __name__ == "__main__":
    main()