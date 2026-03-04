from pathlib import Path
from datetime import datetime
import pandas as pd

class DataStorage:
    def __init__(self, config: dict) -> None:
        stor_config = config["storage"]
        self.output_dir = Path(stor_config["output_dir"])
        self.filename_prefix = stor_config["filename_prefix"]
        self.format = stor_config["format"]
    def save(self, df: pd.DataFrame) -> Path:
        self.output_dir.mkdir(parents=True, exist_ok=True)
        timestamp = datetime.utcnow().strftime("%Y%m%d")
        filename = f"{self.filename_prefix}_{timestamp}.{self.format}"
        file_path = self.output_dir/filename
        if file_path.exists():
            if self.format == "csv":
                old_df = pd.read_csv(file_path)
            elif self.format == "parquet":
                old_df = pd.read_parquet(file_path)
            else:
                raise ValueError("Unsupported format")
            combined = pd.concat([old_df, df])
            combined = combined.drop_duplicates(
            subset=["id", "last_updated"],
            keep="last")
            df = combined
        if self.format == "csv":
            df.to_csv(file_path, index=False)
        elif self.format == "parquet":
            df.to_parquet(file_path, index=False)
        return file_path