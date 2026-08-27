"""
download_dataset.py — Standalone helper to download and prepare the dataset.
Run this if train_model.py has trouble with the UCI URL.

Manual fallback instructions are printed if the download fails.
"""

import sys
import pathlib
import urllib.request
import zipfile

ROOT     = pathlib.Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
DATA_DIR.mkdir(exist_ok=True)

ZIP_URL  = "https://archive.ics.uci.edu/static/public/228/sms+spam+collection.zip"
ZIP_PATH = DATA_DIR / "sms_spam.zip"
RAW_FILE = DATA_DIR / "SMSSpamCollection"
CSV_FILE = DATA_DIR / "dataset.csv"

def main():
    if CSV_FILE.exists():
        print(f"[OK] dataset.csv already exists at {CSV_FILE}")
        return

    print(f"[INFO] Downloading from {ZIP_URL} …")
    try:
        urllib.request.urlretrieve(ZIP_URL, ZIP_PATH)
    except Exception as e:
        print(f"[ERROR] Download failed: {e}")
        print_manual_instructions()
        sys.exit(1)

    with zipfile.ZipFile(ZIP_PATH, "r") as z:
        z.extractall(DATA_DIR)
    ZIP_PATH.unlink(missing_ok=True)

    if not RAW_FILE.exists():
        print("[ERROR] Expected 'SMSSpamCollection' inside the ZIP.")
        print_manual_instructions()
        sys.exit(1)

    import pandas as pd
    df = pd.read_csv(RAW_FILE, sep="\t", header=None, names=["label", "text"])
    df.to_csv(CSV_FILE, index=False)
    print(f"[DONE] Saved {len(df)} rows to {CSV_FILE}")


def print_manual_instructions():
    print("""
Manual download:
  1. Visit https://archive.ics.uci.edu/dataset/228/sms+spam+collection
  2. Download the ZIP file
  3. Extract 'SMSSpamCollection' (tab-separated, no header) into the data/ folder
  4. Run this script again OR convert it manually:

     import pandas as pd
     df = pd.read_csv('data/SMSSpamCollection', sep='\\t', header=None, names=['label','text'])
     df.to_csv('data/dataset.csv', index=False)
""")


if __name__ == "__main__":
    main()
