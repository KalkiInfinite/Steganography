# Decoding text hidden with zero-width spaces

def decode_text(stego):
    zw_space = '\u200b'      # Represents '1'
    zw_non_joiner = '\u200c'  # Represents '0'
    # Build bit list: '1' for zero-width space, '0' for zero-width non-joiner
    bits = ['1' if c == zw_space else '0' if c == zw_non_joiner else '' for c in stego]
    # Filter out any non-recognized characters and group bits into bytes
    clean_bits = [bit for bit in bits if bit in ['0', '1']]
    chars = [chr(int(''.join(clean_bits[i:i+8]), 2)) for i in range(0, len(clean_bits), 8) if len(clean_bits[i:i+8]) == 8]
    return ''.join(chars)

def main():
    print("TEXT STEGANOGRAPHY DECODER")
    print("This program reveals secret messages hidden in zero-width spaces.")
    print("Paste the 'invisible' encoded text below to decode it!")
    print()
    
    # Get user input with clear instructions
    print(" Instructions:")
    print("   1. Copy the invisible encoded text from the encoder")
    print("   2. Paste it below (it will look blank/empty)")
    print("   3. Press Enter to decode your secret message")
    print()
    
    hidden = input(" Paste the hidden (blank) text here: ").strip()
    
    if not hidden:
        print(" Error: No encoded text detected!")
        print(" Make sure you copied the invisible text from the encoder.")
        return
    
    # Check if input contains the required invisible characters
    zw_space_count = hidden.count('\u200b')      # Count '1' bits
    zw_non_joiner_count = hidden.count('\u200c')  # Count '0' bits
    total_bits = zw_space_count + zw_non_joiner_count
    
    print(f"\n Encoded text analysis:")
    print(f"   - Total characters detected: {len(hidden)}")
    print(f"   - Zero-width spaces (\\u200b): {zw_space_count}")
    print(f"   - Zero-width non-joiners (\\u200c): {zw_non_joiner_count}")
    print(f"   - Total valid bits: {total_bits}")
    print(f"   - Complete bytes: {total_bits // 8}")
    print(f"   - Remaining bits: {total_bits % 8}")
    
    if total_bits == 0:
        print(" Error: No zero-width characters found in the input!")
        print(" Make sure you copied the complete invisible text from the encoder.")
        return
    
    if total_bits % 8 != 0:
        print(" Warning: Incomplete byte detected!")
        print(f" Expected bits to be multiple of 8, but got {total_bits}")
        print(f" This suggests the copied text is incomplete or corrupted.")
    
    # Decode the message
    try:
        decoded = decode_text(hidden)
        
        if decoded:
            print(f"\n SUCCESS! Decoded message:")
            print(f" '{decoded}'")
        else:
            print(f"\n Warning: Decoded message is empty.")
            print(f" The encoded text might be corrupted or incomplete.")
            
    except Exception as e:
        print(f"\n Error during decoding: {str(e)}")
        print(f" The encoded text might be corrupted.")

if __name__ == "__main__":
    main()
