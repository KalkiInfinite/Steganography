# Debug script to test the specific problematic cases

from text.textencoding import encode_text
from text.textdecoding import decode_text

def debug_test(message):
    print(f"\n{'='*50}")
    print(f"🧪 DEBUGGING: '{message}'")
    print(f"{'='*50}")
    
    # Show original message details
    print(f"📝 Original message: '{message}'")
    print(f"📏 Length: {len(message)} characters")
    print(f"🔢 ASCII values: {[ord(c) for c in message]}")
    
    # Encode
    encoded = encode_text(message)
    print(f"\n🔒 Encoding process:")
    print(f"   - Binary: {''.join(format(ord(c), '08b') for c in message)}")
    print(f"   - Encoded length: {len(encoded)} characters")
    print(f"   - Zero-width spaces (\\u200b): {encoded.count('\\u200b')}")
    print(f"   - Zero-width non-joiners (\\u200c): {encoded.count('\\u200c')}")
    
    # Decode
    decoded = decode_text(encoded)
    print(f"\n🔓 Decoding process:")
    print(f"   - Decoded: '{decoded}'")
    print(f"   - Decoded length: {len(decoded)} characters")
    print(f"   - ASCII values: {[ord(c) for c in decoded]}")
    
    # Check if matches
    if message == decoded:
        print("✅ SUCCESS: Perfect match!")
    else:
        print("❌ FAILED: Mismatch detected!")
        print(f"   - Original bytes: {message.encode('utf-8')}")
        print(f"   - Decoded bytes:  {decoded.encode('utf-8')}")

# Test the problematic cases
debug_test("kalki")
debug_test("hello this is kalki")

# Test some simple cases too
debug_test("hello")
debug_test("test")
