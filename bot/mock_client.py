import logging
import time
import uuid
import hmac
import hashlib
from urllib.parse import urlencode
from typing import Dict, Any

from bot.config import Config

logger = logging.getLogger(__name__)

class MockBinanceClient:
    """Mock Client for Dry-Run mode testing exact Binance API parity."""
    
    def __init__(self):
        """Initialize mock client."""
        # We load config just to mock the signature generation realistically
        try:
            Config.validate()
            self.api_secret = Config.API_SECRET
            self.base_url = Config.BASE_URL.rstrip('/')
        except Exception as e:
            logger.warning("Config validation failed in mock client, proceeding with dummy values.")
            self.api_secret = "dummy_secret"
            self.base_url = "https://testnet.binancefuture.com"

    def _generate_signature(self, query_string: str) -> str:
        """Generate HMAC SHA256 signature for Binance API using the secret key."""
        return hmac.new(
            self.api_secret.encode('utf-8'),
            query_string.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()

    def place_order(self, **kwargs) -> Dict[str, Any]:
        """
        Simulate placing an order on Binance Futures.
        """
        logger.info("Initiating DRY RUN order placement...")
        
        # Simulate payload exact generation
        params = kwargs.copy()
        current_timestamp = int(time.time() * 1000)
        params['timestamp'] = current_timestamp
        params['recvWindow'] = 5000
        params = {k: v for k, v in params.items() if v is not None}
        
        query_string = urlencode(params)
        signature = self._generate_signature(query_string)
        url = f"{self.base_url}/fapi/v1/order?{query_string}&signature={signature}"
        
        logger.info(f"Endpoint Used: POST {self.base_url}/fapi/v1/order")
        logger.info(f"Request Payload: {params}")
        
        # Realistic Mock Response
        order_id = int(str(uuid.uuid4().int)[:9])
        client_order_id = f"mockOrder_{uuid.uuid4().hex[:10]}"
        is_market = kwargs.get("type", "").upper() == "MARKET"
        
        mock_response = {
            "orderId": order_id,
            "symbol": kwargs.get("symbol", "UNKNOWN"),
            "status": "FILLED" if is_market else "NEW",
            "clientOrderId": client_order_id,
            "price": "0" if is_market else str(kwargs.get("price", "0")),
            "avgPrice": "108500.45" if is_market else "0",
            "origQty": str(kwargs.get("quantity", "0")),
            "executedQty": str(kwargs.get("quantity", "0")) if is_market else "0",
            "cumQty": str(kwargs.get("quantity", "0")) if is_market else "0",
            "cumQuote": "108.5",
            "timeInForce": kwargs.get("timeInForce", "GTC"),
            "type": kwargs.get("type", "MARKET"),
            "reduceOnly": False,
            "closePosition": False,
            "side": kwargs.get("side", "BUY"),
            "positionSide": "BOTH",
            "stopPrice": "0",
            "workingType": "CONTRACT_PRICE",
            "priceProtect": False,
            "origType": kwargs.get("type", "MARKET"),
            "updateTime": current_timestamp,
            "transactTime": current_timestamp
        }
        
        logger.info(f"HTTP Status: 200")
        logger.info(f"Response Payload: {mock_response}")
        logger.info(f"Order successful. Order ID: {order_id}")
        
        # Small delay to simulate network latency
        time.sleep(0.1)
        
        return mock_response
