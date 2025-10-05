# Test script to verify encoding and decoding work together

from text.textencoding import encode_text
from text.textdecoding import decode_text

def test_steganography():
    print("🧪 TESTING STEGANOGRAPHY SYSTEM")
    print("=" * 40)
    
    # Test messages
    test_messages = [
        "Hello",
        "Secret message",
        "Hi there!",
        "123 Test"
    ]
    
    for msg in test_messages:
        print(f"\n📝 Original: '{msg}'")
        
        # Encode
        encoded = encode_text(msg)
        print(f"🔒 Encoded length: {len(encoded)} characters")
        
        # Decode
        decoded = decode_text(encoded)
        print(f"🔓 Decoded: '{decoded}'")
        
        # Check if it matches
        if msg == decoded:
            print("✅ SUCCESS!")
        else:
            print("❌ FAILED!")
        
        print("-" * 30)

if __name__ == "__main__":
    test_steganography()
