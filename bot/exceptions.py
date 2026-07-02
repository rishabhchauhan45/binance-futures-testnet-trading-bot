class BotException(Exception):
    """Base exception for all bot-related errors."""
    pass

class BotConfigError(BotException):
    """Raised when there is an issue with the bot configuration or environment variables."""
    pass

class ValidationError(BotException):
    """Raised when CLI arguments or order parameters fail validation."""
    pass

class BinanceApiError(BotException):
    """Raised when Binance API returns an error or authentication fails."""
    pass

class NetworkError(BotException):
    """Raised when there is a network issue connecting to the Binance API."""
    pass

# ---- Granular Binance API Exceptions ----

class AuthenticationError(BinanceApiError):
    """Raised for API-key format invalid or invalid API-key."""
    pass

class InvalidSignatureError(BinanceApiError):
    """Raised for signature validation failure."""
    pass

class RateLimitError(BinanceApiError):
    """Raised for too many requests."""
    pass

class TimestampError(BinanceApiError):
    """Raised for timestamp outside recvWindow."""
    pass

class PermissionError(BinanceApiError):
    """Raised for invalid permissions (e.g. margin/futures not enabled)."""
    pass
