import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

class CoinGeckoClient:
    def __init__(self, config: dict):
        api_config = config["api"]
        self.base_url = api_config["base_url"] 
        self.endpoint = api_config["endpoint"]
        self.retries = api_config["retries"]
        self.timeout = api_config["timeout"]
        self.vs_currency = api_config["vs_currency"]
        self.per_page = api_config["per_page"]

        self.session: requests.Session = self._create_session()
    def _create_session(self) -> requests.Session:
        retry_strategy = Retry(
            total = self.retries,
            backoff_factor = 1,
            status_forcelist = [429,500,502,503,504],
            allowed_methods = frozenset(["GET"])
        )
        adapter = HTTPAdapter(max_retries=retry_strategy)
        session = requests.Session()
        session.mount("https://", adapter)

        return session
    def fetch_markets(self) -> list[dict]:
        url = f"{self.base_url}{self.endpoint}"
        params = {
            "vs_currency" : self.vs_currency,
            "per_page" : self.per_page
        }
        response = self.session.get(
            url,
            params = params,
            timeout = self.timeout
            )
        response.raise_for_status()
        try:
            data = response.json()
        except ValueError as e:
            raise RuntimeError("Invalid JSON response") from e
        if not isinstance(data, list):
            raise RuntimeError("Unexpected response format")
        return data