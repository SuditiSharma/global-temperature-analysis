"""
download_data.py
----------------
Downloads the NASA GISTEMP global temperature dataset and saves it
to the /data folder ready for the analysis notebook.

Source: https://data.giss.nasa.gov/gistemp/
Dataset: GISTEMP v4 — Global-mean monthly, seasonal, and annual means
"""

import urllib.request
import os

DATA_URL = "https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.csv"
OUTPUT_PATH = "data/global_temp.csv"

def download_data():
    os.makedirs("data", exist_ok=True)
    os.makedirs("plots", exist_ok=True)

    print("Downloading NASA GISTEMP dataset...")
    try:
        urllib.request.urlretrieve(DATA_URL, OUTPUT_PATH)
        print(f"Saved to {OUTPUT_PATH}")
        print("Done. Open climate_analysis.ipynb to run the analysis.")
    except Exception as e:
        print(f"Download failed: {e}")
        print(f"Please download manually from:\n{DATA_URL}\nand save to {OUTPUT_PATH}")

if __name__ == "__main__":
    download_data()
