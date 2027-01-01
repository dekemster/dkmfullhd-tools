# DKMFullHD Tools

A lightweight full-stack media downloader built with **Python**, **FastAPI**, and **`yt-dlp`**, designed to integrate seamlessly with **iOS Shortcuts** for saving uncompressed Full HD videos directly to the iPhone Photos library.

## Features
- FastAPI backend for handling media extraction and download requests.
- Powered by `yt-dlp` for reliable, high-quality (Full HD) video downloads.
- Seamless integration with iOS Shortcuts for one-tap mobile usage.
- Clean, minimal setup ready to run locally or deploy on a server.

## Tech Stack
- **Backend:** Python, FastAPI, Uvicorn
- **Media Engine:** `yt-dlp`
- **Client Integration:** iOS Shortcuts

## Quick Start
```bash
# Clone the repository
git clone https://github.com/dekemster/dkmfullhd-tools.git
cd dkmfullhd-tools

# Install dependencies
pip install -r requirements.txt

# Run the server
uvicorn main:app --reload
```
