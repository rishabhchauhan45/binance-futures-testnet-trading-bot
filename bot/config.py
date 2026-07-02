import os
from dotenv import load_dotenv
from bot.exceptions import BotConfigError

# Load environment variables from .env file
load_dotenv()

class Config:
    """Configuration class for the trading bot."""
    
    API_KEY = os.getenv("API_KEY")
    API_SECRET = os.getenv("API_SECRET")
    BASE_URL = os.getenv("BASE_URL", "https://testnet.binancefuture.com")
    
    @classmethod
    def validate(cls) -> None:
        """
        Validate that all required configuration variables are present.
        
        Raises:
            BotConfigError: If any required configuration is missing.
        """
        missing_vars = []
        if not cls.API_KEY:
            missing_vars.append("API_KEY")
        if not cls.API_SECRET:
            missing_vars.append("API_SECRET")
        if not cls.BASE_URL:
            missing_vars.append("BASE_URL")
            
        if missing_vars:
            raise BotConfigError(
                f"Missing required environment variables: {', '.join(missing_vars)}. "
                "Please ensure they are set in your .env file."
            )
