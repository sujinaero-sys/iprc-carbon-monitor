# small CLI to ingest a CSV: columns must match keys in emission_factors.json, plus 'source'
import pandas as pd
import requests
import json
import sys

API = "http://127.0.0.1:8000/api/ingest"

def ingest_csv(path):
    df = pd.read_csv(path)
    for _, row in df.iterrows():
        src = row.get("source","csv")
        # build data dict excluding source, timestamp
        data = {k: v for k, v in row.to_dict().items() if k not in ("source","timestamp") and pd.notna(v)}
        payload = {"source": src, "data": data}
        res = requests.post(API, json=payload, timeout=30)
        print(res.status_code, res.json())

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python cli_ingest.py sample.csv")
    else:
        ingest_csv(sys.argv[1])
