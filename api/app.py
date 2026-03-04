from fastapi import FastAPI
from apscheduler.schedulers.background import BackgroundScheduler
import pandas as pd
from src.pipeline import main
from pathlib import Path
from datetime import datetime

app = FastAPI()
scheduler = BackgroundScheduler()
timestamp = datetime.utcnow().strftime("%Y%m%d")

CONFIG_PATH = "configs/config.yaml"
DATA_PATH = Path(f"data/raw/crypto_data_{timestamp}.csv")


def run_pipeline():
    try:
        main(CONFIG_PATH)
        print("Pipeline executed successfully")
    except Exception as e:
        print(f"Pipeline error: {e}")


@app.on_event("startup")
def start_scheduler():
    run_pipeline()
    scheduler.add_job(run_pipeline, "interval", minutes=10)
    scheduler.start()


@app.on_event("shutdown")
def shutdown_scheduler():
    scheduler.shutdown()


@app.get("/health")
def health():
    return {"status": "online"}


@app.get("/history")
def get_history():
    if not DATA_PATH.exists():
        return {"message": "No historical data yet"}

    df = pd.read_csv(DATA_PATH)
    return df.to_dict(orient="records")