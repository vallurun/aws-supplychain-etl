import argparse, json, time, random, pathlib
from datetime import datetime

def simulate():
    out_dir = pathlib.Path('data/raw')
    out_dir.mkdir(parents=True, exist_ok=True)
    rows = []
    for i in range(200):
        rows.append({
            "shipment_id": f"SHP-{1000+i}",
            "sc_center": f"SC-{random.randint(1,5)}",
            "route": f"R-{random.randint(1,20)}",
            "status": random.choice(["IN_TRANSIT","DELIVERED","HELD"]),
            "event_time": datetime.utcnow().isoformat()
        })
    import csv, os
    fp = out_dir / "shipments.csv"
    with open(fp, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys())
        w.writeheader()
        w.writerows(rows)
    print(f"Wrote sample raw CSV to {fp}")

def handler(event, context):
    # Placeholder AWS Lambda handler
    print("Received event:", json.dumps(event)[:200])
    return {"ok": True}

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--simulate', action='store_true')
    args = ap.parse_args()
    if args.simulate:
        simulate()
    else:
        print("Run with --simulate to generate sample raw CSV locally.")
