import pandas as pd

class CryptoProcessor:
    REQUIRED_COLUMNS = [
        "id", 
        "symbol",
        "current_price",
        "market_cap",
        "total_volume",
        "price_change_percentage_24h",
        "last_updated"
    ]
    def transform(self, data: list[dict]) -> pd.DataFrame:
        df = pd.DataFrame(data)
        missing = set(self.REQUIRED_COLUMNS) - set(df.columns)
        if missing:
            raise ValueError(f"Missing columns: {missing}.")
        df = df[self.REQUIRED_COLUMNS].copy()
        df = df.rename(columns={
            "current_price": "price",
            "price_change_percentage_24h": "pct_change_24h"
        })
        df["last_updated"] = pd.to_datetime(df["last_updated"], utc= True)
        numeric_cols = [
            "price",
            "market_cap",
            "total_volume",
            "pct_change_24h"
        ]
        df[numeric_cols] = df[numeric_cols].apply(pd.to_numeric, errors= "coerce")
        if df["price"].isnull().any():
            raise ValueError("Null values found in price column.")
        return df