# AWS-Based ETL Pipeline for Supply Chain Analytics (Glue • Lambda • Redshift • CDC)

Minimal, deployable scaffold for a **serverless ETL**: S3 landing → **AWS Glue** transform → **Redshift** load,
with a **Lambda** example for small event-based ingestions and a **CDC** pattern.

## Local Quickstart
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Run Glue job locally with Python (simulated)
python glue_jobs/etl_job.py --input data/raw/ --output data/curated/

# Run Lambda locally
python lambda/ingest_handler.py --simulate
```

## Repo Structure
```
aws-supplychain-etl/
├─ glue_jobs/
│  └─ etl_job.py
├─ lambda/
│  └─ ingest_handler.py
├─ sql/
│  └─ redshift_schema.sql
├─ conf/
│  ├─ config.yaml
│  └─ config.example.yaml
├─ data/               # local-only (gitignored)
├─ requirements.txt
├─ .gitignore
└─ .github/workflows/python-ci.yml
```

## Git Commands
```bash
git init
git add .
git commit -m "Initial commit: AWS Supply Chain ETL"
git branch -M main
git remote add origin https://github.com/vallurun/aws-supplychain-etl.git
git push -u origin main
```
