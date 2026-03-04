import yaml
from pathlib import Path
from src.api_client import CoinGeckoClient
from src.processor import CryptoProcessor
from src.storage import DataStorage
from src.logger import setup_logger


def load_config(path: str) -> dict:
    try:
        with open(path, "r") as f:
            return yaml.safe_load(f)
    except FileNotFoundError as e:
        raise FileNotFoundError(f"The file isn't found in {path}: {e}")
def fail_fast(config):
    if "api" not in config:
        raise KeyError("Missing 'api' section")
    if "storage" not in config:
        raise KeyError("Missing 'storage' section")
    if "logging" not in config:
        raise KeyError("Missing 'logging' section")
    api_required = ["base_url", "endpoint", "vs_currency", "per_page", "retries", "timeout"]
    for key in api_required:
        if key not in config["api"]:
            raise KeyError(f"api: missing '{key}'")
    storage_required = ["output_dir", "filename_prefix", "format"]
    for key in storage_required:
        if key not in config["storage"]:
            raise KeyError(f"storage: missing '{key}'")
    logging_required = ["level"]
    for key in logging_required:
        if key not in config["logging"]:
            raise KeyError(f"logging: missing '{key}'")
def main(config_path: str):
    config = load_config(config_path)
    fail_fast(config)

    logger = setup_logger(config["logging"]["level"])

    try:
        logger.info("Starting pipeline")

        client = CoinGeckoClient(config)
        data = client.fetch_markets()

        processor = CryptoProcessor()
        df = processor.transform(data)

        stor = DataStorage(config)
        file_path = stor.save(df)

        logger.info(f"Fetched {len(data)} records")
        logger.info(f"Saved file to {file_path}")

    except Exception as e:
        logger.exception("Pipeline execution failed")
        raise e

if __name__ == "__main__":
    main()