"""
download_data.py
----------------
Downloads the C-MAPSS FD001 files into the data/ folder.
Run once before anything else:  python src/download_data.py
"""
from pathlib import Path
import urllib.request

BASE = ("https://raw.githubusercontent.com/hankroark/"
        "Turbofan-Engine-Degradation/master/CMAPSSData")
FILES = ["train_FD001.txt", "test_FD001.txt", "RUL_FD001.txt"]


def main():
    data_dir = Path("data")
    data_dir.mkdir(exist_ok=True)
    for f in FILES:
        dest = data_dir / f
        if dest.exists():
            print(f"already have {f}")
            continue
        print(f"downloading {f} ...")
        urllib.request.urlretrieve(f"{BASE}/{f}", dest)
    print("done. files are in ./data/")


if __name__ == "__main__":
    main()
