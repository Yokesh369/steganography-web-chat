# Steganography Web Chat

A Flask web application that demonstrates steganography by hiding encrypted messages in CSS files using End-of-Line (EOL) encoding.

## Setup Instructions

### 1. Install Python Dependencies

Make sure you have Python 3.7+ installed, then install the required packages:

```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install Flask pycryptodome
```

### 2. Run the Application

Navigate to the `stego_chat` directory and run:

```bash
python app.py
```

Or on Windows PowerShell:
```powershell
python app.py
```

### 3. Access the Application

Once the server is running, open your web browser and go to:

```
http://127.0.0.1:5000
```

or

```
http://localhost:5000
```

## How It Works

1. **Encode**: Enter a message, and it will be RSA-encrypted and hidden in `base.css` using EOL steganography (semicolon + space/tab encoding), creating `encoded.css`.

2. **Decode**: Extract and decrypt the hidden message from `encoded.css`.

## Project Structure

```
stego_chat/
├── app.py              # Flask application main file
├── stego_eol.py        # Steganography encoding/decoding functions
├── requirements.txt    # Python dependencies
├── templates/
│   └── index.html     # Web interface template
└── static/
    ├── base.css       # Original CSS file (cover)
    └── encoded.css    # CSS file with hidden message (generated)
```

## Features

- RSA encryption for message security
- EOL (End-of-Line) steganography in CSS files
- Web-based interface for easy encoding/decoding
- Download capability for encoded CSS files

