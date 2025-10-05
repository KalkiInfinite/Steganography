# 🔒 Steganography Suite - Hide Secrets in Plain Sight

A comprehensive collection of steganography tools for hiding secret messages in text, images, and audio files. This suite demonstrates three different steganography techniques using Python.

## 📋 Table of Contents
- [Overview](#overview)
- [Installation](#installation)
- [Text Steganography](#text-steganography)
- [Image Steganography](#image-steganography)
- [Audio Steganography](#audio-steganography)
- [Usage Examples](#usage-examples)
- [Technical Details](#technical-details)
- [Troubleshooting](#troubleshooting)
- [Security Considerations](#security-considerations)

## 🌟 Overview

Steganography is the art of hiding information in plain sight. This suite provides three methods:

1. **Text Steganography** - Hide messages using invisible Unicode characters
2. **Image Steganography** - Embed messages in image pixels using LSB technique
3. **Audio Steganography** - Conceal messages in audio waveforms using LSB technique

### ✨ Features
- 💻 User-friendly command-line interfaces
- 🛡️ Comprehensive error handling and validation
- 📊 Detailed statistics and capacity information
- 🔍 Professional encoding/decoding workflows
- 📁 Flexible file path handling
- 🎯 High-quality output with no visible/audible degradation

## 🚀 Installation

### Prerequisites
```bash
# For image steganography
pip install Pillow

# All other tools use Python standard library only
```

### Setup
```bash
git clone <your-repository>
cd steganography-suite
```

## 📝 Text Steganography

Hide secret messages using invisible Unicode characters (zero-width spaces).

### Files
- `textencoding.py` - Encode messages into invisible text
- `textdecoding.py` - Decode messages from invisible text

### How it Works
- Uses two invisible Unicode characters:
  - `\u200b` (zero-width space) represents binary '1'
  - `\u200c` (zero-width non-joiner) represents binary '0'
- Converts text to binary, then to invisible characters
- Output appears completely empty but contains encoded message

### Usage

#### Encoding
```bash
python3 textencoding.py
```
- Enter your secret message
- Copy the invisible text from the file `encoded_message.txt`
- Paste anywhere to hide your message!

#### Decoding
```bash
python3 textdecoding.py
```
- Paste the invisible encoded text
- Get your original message back

### Example
```
Input: "Hello World"
Output: ‌​​‌​‌‌‌‌​​‌‌​‌​‌​​‌​​‌‌‌​​‌​​‌‌‌​​‌​​‌​‌‌​
Decoded: "Hello World"
```

## 🖼️ Image Steganography

Hide messages inside image pixels using Least Significant Bit (LSB) technique.

### Files
- `imgencoder.py` - Hide messages in images
- `imgdecoder.py` - Extract messages from images
- `create_test_wav.py` - Create test images (if needed)

### How it Works
- Modifies the least significant bit of RGB values
- Changes are invisible to human eye
- Extremely high capacity (3 bits per pixel)
- Works with RGB images

### Usage

#### Encoding
```bash
python3 imgencoder.py
```
- Specify cover image path (default: `cover_image.jpg`)
- Enter secret message
- Get encoded image with hidden message

#### Decoding
```bash
python3 imgdecoder.py
```
- Specify encoded image path
- Extract hidden message

### Requirements
- **PIL/Pillow library**: `pip install Pillow`
- **RGB images**: JPEG, PNG formats supported
- **File format**: Images are converted to RGB if needed

### Example Capacity
- 1920×1080 image = ~6.2 million characters capacity
- 800×600 image = ~1.4 million characters capacity

## 🎵 Audio Steganography

Embed messages in audio waveforms using LSB technique.

### Files
- `audencoding.py` - Hide messages in audio
- `auddecoding.py` - Extract messages from audio
- `create_test_wav.py` - Generate test WAV files

### How it Works
- Modifies least significant bit of audio samples
- No audible difference in output
- Massive capacity in audio files
- Works with WAV format only

### Usage

#### Encoding
```bash
python3 audencoding.py
```
- Specify cover audio path (default: `audio.wav`)
- Enter secret message
- Get encoded audio with hidden message

#### Decoding
```bash
python3 auddecoding.py
```
- Specify encoded audio path
- Extract hidden message

### Requirements
- **WAV format only**: Use `ffmpeg` to convert other formats
- **Conversion**: `ffmpeg -i input.mp3 output.wav`

### Example Capacity
- 1 minute audio = ~2.6 million characters capacity
- 5 minute audio = ~13 million characters capacity

## 💡 Usage Examples

### Complete Workflow Example

#### Text Steganography
```bash
# Encode
python3 textencoding.py
> Enter message: "Secret meeting at 3 PM"
> Creates: encoded_message.txt

# Decode
python3 textdecoding.py
> Paste invisible text
> Output: "Secret meeting at 3 PM"
```

#### Image Steganography
```bash
# Encode
python3 imgencoder.py
> Cover image: photo.jpg
> Message: "Hidden data"
> Output: stego_photo.png

# Decode
python3 imgdecoder.py
> Encoded image: stego_photo.png
> Output: "Hidden data"
```

#### Audio Steganography
```bash
# Create test audio
python3 create_test_wav.py

# Encode
python3 audencoding.py
> Cover audio: test_audio.wav
> Message: "Audio secret"
> Output: encoded_audio.wav

# Decode
python3 auddecoding.py
> Encoded audio: encoded_audio.wav
> Output: "Audio secret"
```

## 🔧 Technical Details

### Text Steganography
- **Method**: Unicode zero-width characters
- **Encoding**: UTF-8 compatible
- **Capacity**: Unlimited (invisible characters)
- **Detection**: Very difficult without tools

### Image Steganography
- **Method**: LSB modification in RGB channels
- **Algorithm**: Least Significant Bit replacement
- **Formats**: JPEG, PNG (converted to RGB)
- **Quality**: No visible degradation
- **Capacity**: 3 bits per pixel

### Audio Steganography
- **Method**: LSB modification in audio samples
- **Format**: WAV (16-bit PCM)
- **Quality**: No audible degradation
- **Capacity**: 1 bit per audio sample
- **Frequency**: Works with any sample rate

## 🛠️ Troubleshooting

### Common Issues

#### Text Steganography
```
❌ Issue: "No zero-width characters found"
✅ Solution: Copy from encoded_message.txt file, not terminal

❌ Issue: "Incomplete byte detected"
✅ Solution: Copy complete invisible text, don't truncate
```

#### Image Steganography
```
❌ Issue: "PIL library not found"
✅ Solution: pip install Pillow

❌ Issue: "Message too long"
✅ Solution: Use larger image or shorter message

❌ Issue: "Image format not supported"
✅ Solution: Convert to JPEG/PNG format
```

#### Audio Steganography
```
❌ Issue: "File does not start with RIFF id"
✅ Solution: Convert to WAV format using ffmpeg

❌ Issue: "Message too long"
✅ Solution: Use longer audio or shorter message

❌ Issue: "No hidden message found"
✅ Solution: Make sure audio was encoded with this tool
```

### File Format Conversions

#### Audio Conversion
```bash
# MP3 to WAV
ffmpeg -i input.mp3 output.wav

# Any format to WAV
ffmpeg -i input.m4a output.wav
```

#### Image Conversion
```bash
# Any format to JPEG
ffmpeg -i input.webp output.jpg

# Any format to PNG
ffmpeg -i input.gif output.png
```

## 🔐 Security Considerations

### Strengths
- **Text**: Completely invisible, difficult to detect
- **Image**: No visible changes, looks identical
- **Audio**: No audible changes, sounds identical
- **All**: No metadata modifications

### Limitations
- **Text**: Vulnerable to Unicode normalization
- **Image**: Detectable with statistical analysis
- **Audio**: Detectable with advanced audio analysis
- **All**: Not encrypted (consider adding encryption layer)

### Best Practices
1. **Use strong cover files** (high quality, appropriate size)
2. **Keep messages reasonably short** (use <10% of capacity)
3. **Add encryption** for sensitive data
4. **Test extraction** before relying on encoded data
5. **Keep backup** of original files

## 📊 Performance Metrics

| Method | Capacity | Quality Loss | Detection Difficulty | Speed |
|--------|----------|--------------|---------------------|-------|
| Text | Unlimited | None | Very High | Fast |
| Image | ~3 bits/pixel | None (visual) | Medium | Medium |
| Audio | ~1 bit/sample | None (audible) | Medium | Slow |

## 🤝 Contributing

Feel free to contribute improvements:
- Enhanced encoding algorithms
- Additional file format support
- GUI interfaces
- Encryption integration
- Mobile app versions

## 📄 License

This project is for educational purposes. Use responsibly and in accordance with local laws.

---

**⚠️ Disclaimer**: These tools are for educational and legitimate privacy purposes only. Users are responsible for compliance with applicable laws and regulations.
