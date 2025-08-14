import argparse, os, pandas as pd, pathlib, yaml

def transform(df: pd.DataFrame) -> pd.DataFrame:
    # Example transforms: clean columns, filter bad rows
    df = df.dropna(subset=['shipment_id','status'])
    df['status'] = df['status'].str.lower().str.strip()
    return df

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--input', required=True, help='raw input folder (csv files)')
    ap.add_argument('--output', required=True, help='curated output folder')
    args = ap.parse_args()

    pathlib.Path(args.output).mkdir(parents=True, exist_ok=True)

    # concat all CSVs
    frames = []
    for fp in pathlib.Path(args.input).glob('*.csv'):
        frames.append(pd.read_csv(fp))
    if not frames:
        print("No input files found.")
        return
    df = pd.concat(frames, ignore_index=True)
    out = transform(df)
    out.to_csv(os.path.join(args.output, 'shipments_curated.csv'), index=False)
    print(f"Wrote {len(out)} curated rows to {args.output}")

if __name__ == '__main__':
    main()
