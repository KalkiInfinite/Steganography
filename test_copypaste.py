# Test the actual copy-paste workflow

from text.textencoding import encode_text
from text.textdecoding import decode_text

def test_copy_paste_workflow():
    print("🧪 TESTING ACTUAL COPY-PASTE WORKFLOW")
    print("="*50)
    
    # Test message
    original = "kalki"
    print(f"📝 Original: '{original}'")
    
    # Encode
    encoded = encode_text(original)
    print(f"🔒 Encoded length: {len(encoded)}")
    print(f"🔍 Encoded (repr): {repr(encoded)}")
    
    # Simulate what gets saved to a file
    with open('/tmp/encoded_test.txt', 'w', encoding='utf-8') as f:
        f.write(encoded)
    
    # Read it back
    with open('/tmp/encoded_test.txt', 'r', encoding='utf-8') as f:
        read_back = f.read()
    
    print(f"📁 Read back length: {len(read_back)}")
    print(f"📁 Read back (repr): {repr(read_back)}")
    print(f"🔍 Are they the same? {encoded == read_back}")
    
    # Try decoding the read-back version
    decoded = decode_text(read_back)
    print(f"🔓 Decoded: '{decoded}'")
    print(f"✅ Success? {original == decoded}")
    
    # Let's also check what happens with manual input simulation
    print(f"\n" + "="*50)
    print("🧪 SIMULATING MANUAL PASTE WITH TRAILING SPACES")
    
    # Simulate common copy-paste issues
    test_cases = [
        encoded,  # Perfect case
        encoded + " ",  # Trailing space
        " " + encoded,  # Leading space
        encoded + "\n",  # Trailing newline
        encoded.replace('\u200b', ''),  # Missing zero-width spaces
        encoded[:len(encoded)//2],  # Truncated
    ]
    
    for i, test_case in enumerate(test_cases):
        print(f"\n🧪 Test case {i+1}:")
        print(f"   Length: {len(test_case)}")
        print(f"   Repr: {repr(test_case[:50])}{'...' if len(test_case) > 50 else ''}")
        try:
            result = decode_text(test_case)
            print(f"   Result: '{result}'")
            print(f"   Match: {result == original}")
        except Exception as e:
            print(f"   Error: {e}")

test_copy_paste_workflow()
