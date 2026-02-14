# Instagram Reel Downloader Demo

A simple Python script to download Instagram reels using the Instaloader library.

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Using the demo URL (default) - Without Login

```bash
python instagram_reel_downloader.py
```

**Note:** Without login, you may encounter 403 Forbidden errors due to Instagram's restrictions.

### Using with Login (Recommended)

```bash
python instagram_reel_downloader.py --login YOUR_USERNAME
```

You'll be prompted for your password. The session will be saved for future use.

### Using your own reel URL with Login

```bash
python instagram_reel_downloader.py --login YOUR_USERNAME "https://www.instagram.com/reel/YOUR_REEL_ID/"
```

## Features

- Downloads Instagram reels from URL
- Saves videos to a `downloads` folder
- Simple command-line interface
- Static demo URL included for testing

## Notes

- The script uses a public reel URL by default for demo purposes
- Replace the `DEMO_REEL_URL` variable in the script with your target URL
- Downloaded files are saved in the `downloads` directory
- For private content, you may need to authenticate (see Instaloader documentation)

## Disclaimer

This tool is for educational purposes only. Respect Instagram's Terms of Service and content creators' rights.
