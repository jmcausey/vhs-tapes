import sys
import time
import requests
from bs4 import BeautifulSoup

STREAM_URL = "https://archive.org/stream/in.ernet.dli.2015.207614/2015.207614.Finnegans-Wake_djvu.txt"
DOWNLOAD_URL = "https://archive.org/download/in.ernet.dli.2015.207614/2015.207614.Finnegans-Wake_djvu.txt"

def fetch_text(use_raw_download=True):
    url = DOWNLOAD_URL if use_raw_download else STREAM_URL
    response = requests.get(url, timeout=60)
    response.raise_for_status()

    if use_raw_download:
        return response.text

    soup = BeautifulSoup(response.text, "html.parser")
    pre_tag = soup.find("pre")
    if not pre_tag:
        raise ValueError("Could not find the text container on the page.")
    return pre_tag.get_text()

def print_full_text(text, line_delay=0.002):
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    start_idx = next((i for i, l in enumerate(lines) if "riverrun" in l.lower()), 0)

    for line in lines[start_idx:]:
        sys.stdout.write(line + "\n")
        sys.stdout.flush()
        if line_delay:
            time.sleep(line_delay)

if __name__ == "__main__":
    try:
        novel_text = fetch_text(use_raw_download=True)
        print_full_text(novel_text, line_delay=0.0)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
