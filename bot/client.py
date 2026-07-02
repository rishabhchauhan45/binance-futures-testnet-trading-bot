import logging
import hmac
import hashlib
import time
from typing import Dict, Any
import requests
from urllib.parse import urlencode

from bot.config import Config
from bot.exceptions import (
    BinanceApiError,
    NetworkError,
    AuthenticationError,
    InvalidSignatureError,
    RateLimitError,
    TimestampError,
    PermissionError
)

logger = logging.getLogger(__name__)

class BinanceFuturesClient:
    """Direct REST client for Binance Futures Testnet (LIVE MODE)."""

    def __init__(self):
        """Initialize the client and validate configuration."""
        try:
            Config.validate()
            self.api_key = Config.API_KEY
            self.api_secret = Config.API_SECRET
            self.base_url = Config.BASE_URL.rstrip('/')
        except Exception as e:
            logger.error(f"Failed to initialize Binance Client: {e}", exc_info=True)
            raise

    def _generate_signature(self, query_string: str) -> str:
        """Generate HMAC SHA256 signature for Binance API using the secret key."""
        return hmac.new(
            self.api_secret.encode('utf-8'),
            query_string.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()

    def _handle_api_error(self, response: requests.Response) -> None:
        """Parse Binance error codes and raise appropriate granular exceptions."""
        try:
            data = response.json()
            code = data.get("code", 0)
            msg = data.get("msg", "Unknown error")
        except ValueError:
            raise BinanceApiError(f"HTTP {response.status_code}: {response.text}")

        error_message = f"[{code}] {msg}"
        
        if code in (-2014, -2015):
            raise AuthenticationError(f"Authentication Failure: {error_message}")
        elif code == -1022:
            raise InvalidSignatureError(f"Signature Error: {error_message}")
        elif code == -1003:
            raise RateLimitError(f"Rate Limit Exceeded: {error_message}")
        elif code == -1021:
            raise TimestampError(f"Timestamp Error: {error_message}")
        elif code == -2010:
            raise BinanceApiError(f"Order Rejected: {error_message}")
        else:
            raise BinanceApiError(f"Binance API Error: {error_message}")

    def _dispatch_request(self, method: str, endpoint: str, params: Dict[str, Any] = None) -> Dict[str, Any]:
        """Send authenticated request to Binance API."""
        if params is None:
            params = {}

        params['timestamp'] = int(time.time() * 1000)
        params['recvWindow'] = 5000
        params = {k: v for k, v in params.items() if v is not None}

        query_string = urlencode(params)
        signature = self._generate_signature(query_string)
        
        query_string += f"&signature={signature}"
        url = f"{self.base_url}{endpoint}?{query_string}"

        headers = {
            'X-MBX-APIKEY': self.api_key
        }

        logger.info(f"Endpoint Used: {method.upper()} {self.base_url}{endpoint}")
        logger.info(f"Request Payload: {params}")

        try:
            response = requests.request(method, url, headers=headers, timeout=10)
            
            logger.info(f"HTTP Status: {response.status_code}")
            logger.info(f"Response Payload: {response.text}")
            
            if response.status_code != 200:
                self._handle_api_error(response)
                
            return response.json()

        except requests.exceptions.RequestException as e:
            logger.error(f"Network Failure while contacting Binance: {e}")
            raise NetworkError(f"Network Failure: Could not reach Binance. {e}") from e

    def place_order(self, **kwargs) -> Dict[str, Any]:
        """
        Send a futures order request to Binance using direct REST.
        """
        try:
            logger.info("Initiating LIVE order placement...")
            response = self._dispatch_request('POST', '/fapi/v1/order', params=kwargs)
            logger.info(f"Order successful. Order ID: {response.get('orderId')}")
            return response
        except Exception as e:
            logger.error(f"Error during order placement: {e}")
            raise
