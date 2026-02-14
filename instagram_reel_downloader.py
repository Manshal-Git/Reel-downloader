"""
Instagram Reel Downloader Demo
A simple script to download Instagram reels using Instaloader
"""

import instaloader
import sys
import os
from pathlib import Path
from getpass import getpass

# Static Instagram reel URL for demo (replace with your target URL)
DEMO_REEL_URL = "https://www.instagram.com/reel/DBnHjaXCiyM/?igsh=dTg4ejJqemFzNzd4"


def download_reel(reel_url, output_dir="downloads", username=None):
    """
    Download an Instagram reel from the given URL
    
    Args:
        reel_url (str): Instagram reel URL
        output_dir (str): Directory to save downloaded content
        username (str): Instagram username for login (optional)
    """
    try:
        # Create Instaloader instance
        loader = instaloader.Instaloader(
            download_videos=True,
            download_video_thumbnails=False,
            download_geotags=False,
            download_comments=False,
            save_metadata=False,
            compress_json=False,
            dirname_pattern=output_dir
        )
        
        # Login if username provided
        if username:
            print(f"Logging in as {username}...")
            
            # Try to load session
            session_file = f".instaloader-session-{username}"
            try:
                loader.load_session_from_file(username, session_file)
                print("✓ Loaded existing session")
            except FileNotFoundError:
                print("No existing session found. Please login:")
                password = getpass("Password: ")
                loader.login(username, password)
                loader.save_session_to_file(session_file)
                print("✓ Session saved for future use")
        else:
            print("⚠ Running without login - may encounter 403 errors")
            print("  Use --login flag to authenticate")
        
        # Extract shortcode from URL
        shortcode = reel_url.split("/reel/")[1].split("?")[0].strip("/")
        
        print(f"\nDownloading reel: {shortcode}")
        print(f"URL: {reel_url}")
        
        # Get post from shortcode
        post = instaloader.Post.from_shortcode(loader.context, shortcode)
        
        # Download the reel
        loader.download_post(post, target=output_dir)
        
        print(f"\n✓ Download completed successfully!")
        print(f"Files saved to: {Path(output_dir).absolute()}")
        
    except instaloader.exceptions.ConnectionException as e:
        print(f"\n✗ Connection error: {str(e)}")
        print("Tip: Try logging in with --login YOUR_USERNAME")
        sys.exit(1)
    except Exception as e:
        print(f"\n✗ Error downloading reel: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    # Parse command line arguments
    username = ""
    reel_url = DEMO_REEL_URL
    
    args = sys.argv[1:]
    i = 0
    while i < len(args):
        if args[i] == "--login" and i + 1 < len(args):
            username = args[i + 1]
            i += 2
        else:
            reel_url = args[i]
            i += 1
    
    print("=" * 50)
    print("Instagram Reel Downloader Demo")
    print("=" * 50)
    
    download_reel(reel_url, username=username)
