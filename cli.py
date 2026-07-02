import argparse
import sys
import logging
import time

from bot.logging_config import setup_logging
from bot.validators import validate_order_params
from bot.client import BinanceFuturesClient
from bot.mock_client import MockBinanceClient
from bot.orders import place_market_order, place_limit_order
from bot.exceptions import BotException
from bot.utils import print_error, print_order_summary, print_info, print_result

# Initialize logging for the main entry point
setup_logging()
logger = logging.getLogger(__name__)

def parse_arguments() -> argparse.Namespace:
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot",
        formatter_class=argparse.RawTextHelpFormatter
    )
    
    parser.add_argument(
        "--symbol",
        type=str,
        required=True,
        help="Trading pair symbol (e.g., BTCUSDT)"
    )
    parser.add_argument(
        "--side",
        type=str,
        required=True,
        choices=["BUY", "SELL"],
        help="Order side (BUY or SELL)"
    )
    parser.add_argument(
        "--type",
        type=str,
        required=True,
        choices=["MARKET", "LIMIT"],
        help="Order type (MARKET or LIMIT)"
    )
    parser.add_argument(
        "--quantity",
        type=float,
        required=True,
        help="Order quantity (e.g., 0.001)"
    )
    parser.add_argument(
        "--price",
        type=float,
        required=False,
        help="Order price (Required for LIMIT orders)"
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Run in dry-run mode (does not send request to Binance, returns mock response)"
    )
    
    return parser.parse_args()

def main() -> None:
    """Main execution function for the CLI application."""
    args = parse_arguments()
    start_time = time.time()
    
    # Log the incoming CLI arguments safely
    logger.info(
        f"Application startup. Arguments: symbol={args.symbol}, side={args.side}, "
        f"type={args.type}, quantity={args.quantity}, price={args.price}, dry_run={args.dry_run}"
    )

    try:
        # --- VALIDATION ---
        validate_order_params(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price
        )

        # --- DEPENDENCY INJECTION ---
        if args.dry_run:
            client = MockBinanceClient()
        else:
            client = BinanceFuturesClient()

        # --- ORDER SUMMARY (REQUEST) ---
        request_details = {
            "Symbol": args.symbol.upper(),
            "Side": args.side.upper(),
            "Type": args.type.upper(),
            "Quantity": args.quantity
        }
        if args.type.upper() == "LIMIT":
            request_details["Price"] = args.price
            
        print_order_summary("ORDER REQUEST", request_details, style="cyan")

        # --- PLACE ORDER ---
        if args.type.upper() == "MARKET":
            response = place_market_order(
                client=client,
                symbol=args.symbol.upper(),
                side=args.side.upper(),
                quantity=args.quantity
            )
        else:
            response = place_limit_order(
                client=client,
                symbol=args.symbol.upper(),
                side=args.side.upper(),
                quantity=args.quantity,
                price=args.price
            )

        # --- ORDER SUMMARY (RESPONSE) ---
        response_details = {
            "Order ID": response.order_id,
            "Status": response.status,
            "Executed Qty": response.executed_qty,
            "Average Price": response.avg_price
        }
        print_order_summary("ORDER RESPONSE", response_details, style="cyan")

        # --- EXECUTION RESULT ---
        execution_time = time.time() - start_time
        logger.info(f"Execution completed in {execution_time:.3f}s")
        print_result(True)

    except BotException as e:
        # Expected application errors (Validation, Config, API, Network)
        logger.warning(f"Application error: {e}")
        print_error(str(e))
        print_result(False)
        sys.exit(1)
    except KeyboardInterrupt:
        logger.info("Process interrupted by user.")
        print("\nProcess interrupted by user.")
        sys.exit(0)
    except Exception as e:
        # Unexpected errors
        logger.error(f"Unexpected exception occurred: {e}", exc_info=True)
        print_error("An unexpected error occurred. Please check the logs for details.")
        print_result(False)
        sys.exit(1)

if __name__ == "__main__":
    main()
