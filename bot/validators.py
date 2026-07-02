from typing import Optional
from bot.exceptions import ValidationError

def validate_order_params(symbol: str, side: str, order_type: str, quantity: float, price: Optional[float] = None) -> None:
    """
    Validate order parameters before sending to Binance.
    
    Args:
        symbol: The trading pair symbol (e.g., 'BTCUSDT').
        side: The order side ('BUY' or 'SELL').
        order_type: The order type ('MARKET' or 'LIMIT').
        quantity: The order quantity.
        price: The order price (required for LIMIT orders).
        
    Raises:
        ValidationError: If any parameter is invalid.
    """
    if not symbol or not isinstance(symbol, str):
        raise ValidationError("Symbol must be a non-empty string.")
        
    symbol = symbol.strip().upper()
    if len(symbol) == 0:
        raise ValidationError("Symbol cannot be empty.")

    side = side.strip().upper()
    if side not in ("BUY", "SELL"):
        raise ValidationError(f"Invalid side '{side}'. Side must be BUY or SELL.")

    order_type = order_type.strip().upper()
    if order_type not in ("MARKET", "LIMIT"):
        raise ValidationError(f"Invalid order type '{order_type}'. Type must be MARKET or LIMIT.")

    if quantity <= 0:
        raise ValidationError("Quantity must be greater than zero.")

    if order_type == "LIMIT":
        if price is None:
            raise ValidationError("LIMIT orders require a --price.")
        if price <= 0:
            raise ValidationError("Price must be greater than zero for LIMIT orders.")
