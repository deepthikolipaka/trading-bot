import hashlib
import hmac
import time
from typing import Optional
from urllib.parse import urlencode
import requests
from .logging_config import get_logger

logger = get_logger("client")
BASE_URL = "https://testnet.binancefuture.com"

class BinanceClient:
    def __init__(self, api_key: str, api_secret: str):
        self.api_key = api_key
        self.api_secret = api_secret
        self.session = requests.Session()
        self.session.headers.update({
            "X-MBX-APIKEY": self.api_key,
            "Content-Type": "application/x-www-form-urlencoded",
        })
        logger.info("BinanceClient initialised (testnet)")

    def _sign(self, params: dict) -> dict:
        params["timestamp"] = int(time.time() * 1000)
        query_string = urlencode(params)
        signature = hmac.new(
            self.api_secret.encode("utf-8"),
            query_string.encode("utf-8"),
            hashlib.sha256,
        ).hexdigest()
        params["signature"] = signature
        return params

    def _request(self, method: str, endpoint: str, params: Optional[dict] = None, sign: bool = True) -> dict:
        params = params or {}
        if sign:
            params = self._sign(params)
        url = f"{BASE_URL}{endpoint}"
        logger.debug("REQUEST  %s %s | params: %s", method.upper(), endpoint,
                     {k: v for k, v in params.items() if k != "signature"})
        try:
            if method.upper() == "GET":
                response = self.session.get(url, params=params, timeout=10)
            else:
                response = self.session.post(url, data=params, timeout=10)
            logger.debug("RESPONSE %s | body: %s", response.status_code, response.text[:500])
            response.raise_for_status()
            return response.json()
        except requests.exceptions.ConnectionError:
            logger.error("Network error: cannot reach %s", BASE_URL)
            raise
        except requests.exceptions.Timeout:
            logger.error("Request timed out for %s", endpoint)
            raise
        except requests.exceptions.HTTPError as e:
            error_body = e.response.text if e.response else "no body"
            logger.error("HTTP error %s: %s", e.response.status_code if e.response else "?", error_body)
            raise

    def place_order(self, params: dict) -> dict:
        return self._request("POST", "/fapi/v1/order", params=params)

    def test_connectivity(self) -> bool:
        try:
            self._request("GET", "/fapi/v1/ping", sign=False)
            logger.info("Connectivity test passed ✓")
            return True
        except Exception:
            logger.error("Connectivity test failed ✗")
            return False