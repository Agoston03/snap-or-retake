import sys
from pathlib import Path
 
import numpy as np
import pandas as pd


PRED, TARGET, OK = "pred", "usability", "eval_ok"


def rmse(df):
    return float(np.sqrt(((df[PRED] - df[TARGET]) ** 2).mean()))

def main():
    if len(sys.argv) != 2:
        sys.exit("usage: python scripts/oof.py models/<name>")
    folder = Path(sys.argv[1])

    files = sorted(folder.glob("*_val.csv"))
    if len(files) != 4:
        sys.exit(f"expected 4 *_val.csv files in {folder}, found {len(files)}")

    parts = []
    for f in files:
        df = pd.read_csv(f)
        missing = {PRED, TARGET, OK} - set(df.columns)
        if missing:
            sys.exit(f"{f.name}: missing columns {missing}; has {list(df.columns)}")
        df = df[df[OK] == 1]
        print(f"{f.name}: RMSE {rmse(df):.4f} on {len(df)}")
        parts.append(df)

    pooled = pd.concat(parts, ignore_index=True)
    print(f"out-of-fold RMSE {rmse(pooled):.4f} on {len(pooled)} photographs")
 
 
if __name__ == "__main__":
    main()