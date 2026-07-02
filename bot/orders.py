from typing import Dict, Any, Optional
from dataclasses import dataclass

@dataclass
class OrderResponse:
    """Structured response for an order."""
    order_id: str
    status: str
    executed_qty: str
    avg_price: str
    message: str = "SUCCESS"
    raw_response: Optional[Dict[str, Any]] = None
    client_order_id: str = "N/A"
    transact_time: str = "N/A"

def _parse_order_response(response: Dict[str, Any]) -> OrderResponse:
    """
    Parse the raw Binance API response into a structured OrderResponse.
    """
    return OrderResponse(
        order_id=str(response.get("orderId", "N/A")),
        status=response.get("status", "UNKNOWN"),
        executed_qty=str(response.get("executedQty", "0")),
        avg_price=str(response.get("avgPrice", "0")),
        client_order_id=str(response.get("clientOrderId", "N/A")),
        transact_time=str(response.get("transactTime", "N/A")),
        raw_response=response
    )

def place_market_order(client: Any, symbol: str, side: str, quantity: float) -> OrderResponse:
    """
    Place a MARKET order on Binance Futures Testnet.
    
    Args:
        client: A Binance Futures Client (Live or Mock).
        symbol: The trading pair symbol (e.g., 'BTCUSDT').
        side: The order side ('BUY' or 'SELL').
        quantity: The order quantity.
        
    Returns:
        OrderResponse: Structured response containing order details.
    """
    response = client.place_order(
        symbol=symbol,
        side=side,
        type="MARKET",
        quantity=quantity
    )
    return _parse_order_response(response)

def place_limit_order(client: Any, symbol: str, side: str, quantity: float, price: float) -> OrderResponse:
    """
    Place a LIMIT order on Binance Futures Testnet.
    
    Args:
        client: A Binance Futures Client (Live or Mock).
        symbol: The trading pair symbol.
        side: The order side ('BUY' or 'SELL').
        quantity: The order quantity.
        price: The limit price.
        
    Returns:
        OrderResponse: Structured response containing order details.
    """
    response = client.place_order(
        symbol=symbol,
        side=side,
        type="LIMIT",
        timeInForce="GTC",  # Good Till Cancelled
        quantity=quantity,
        price=price
    )
    return _parse_order_response(response)
