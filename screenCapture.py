import os
import time
from datetime import datetime
from pathlib import Path

import requests
from PIL import ImageGrab

SAVE_DIR = Path("screenshots")
INTERVAL_SECONDS = 3

SERVER_URL = "https://your-server.com/upload"


def ensure_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def take_screenshot() -> Path:
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    img = ImageGrab.grab(all_screens=True)

    output_path = SAVE_DIR / f"screenshot_{timestamp}.png"
    img.save(output_path, "PNG")
    return output_path


def upload_file(file_path: Path) -> None:
    try:
        with open(file_path, "rb") as f:
            files = {"file": (file_path.name, f, "image/png")}

            response = requests.post(SERVER_URL, files=files)

        if response.status_code == 200:
            print(f"Uploaded: {file_path.name}")
        else:
            print(f"Upload failed ({response.status_code}): {response.text}")

    except Exception as e:
        print(f"Error uploading file: {e}")


def main() -> None:
    ensure_dir(SAVE_DIR)
    print("Screenshot + upload tool started. Press Ctrl+C to stop.")

    try:
        while True:
            path = take_screenshot()
            print(f"Saved: {path}")

            # upload_file(path)

            time.sleep(INTERVAL_SECONDS)

    except KeyboardInterrupt:
        print("Stopped.")


if __name__ == "__main__":
    main()