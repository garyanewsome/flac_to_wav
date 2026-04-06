# FLAC to WAV Converter

A simple, lossless Python command-line utility to convert FLAC audio files to WAV format.

Since FLAC is simply a compressed version of raw WAV data, this conversion is completely lossless—meaning no reduction in audio quality. This script utilizes `pydub`, which acts as a wrapper around `ffmpeg`, to quickly batch process entire directories of audio.

## Prerequisites

1. **Python 3** installed on your system.
2. **FFmpeg** installed and accessible in your system's PATH.
   - *macOS:* `brew install ffmpeg`
   - *Linux:* `sudo apt install ffmpeg`
   - *Windows:* Download from the official site and add to your Environment Variables.

## Installation

1. Clone or navigate to this repository.
2. It's recommended to create a Python virtual environment to manage dependencies:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On macOS/Linux
   # On Windows: .\venv\Scripts\activate
   ```
3. Install the required libraries:
   ```bash
   pip install pydub
   ```

## Usage

This tool is designed to be run from your terminal and processes all `.flac` files found in a specified directory.

**Basic Usage (Keep Both Versions)**
This reads the FLAC files, converts them, and saves the new `.wav` files in the exact same directory, leaving the original FLACs untouched.
```bash
python flac_to_wav.py /path/to/your/music_folder
```

**Send Output to a Different Folder**
Use the `--output` or `-o` flag if you want to keep your source FLAC directory clean and save all the newly generated WAV files to a separate location.
```bash
python flac_to_wav.py /path/to/your/music_folder --output /path/to/output_folder
```

**Replace Originals (Save Disk Space)**
WAV files are uncompressed and significantly larger than FLAC files. If you do not have enough storage to keep both copies, use the `--delete` or `-d` flag. This will generate the WAV file and **permanently delete** the original FLAC file. 
```bash
python flac_to_wav.py /path/to/your/music_folder --delete
```

> **Warning:** Please be absolutely sure you want to delete your FLAC files before using the `--delete` flag. It is highly recommended to run a test on a copied folder first!

## Get Help
For a quick reminder of arguments at any time, run:
```bash
python flac_to_wav.py -h
```
