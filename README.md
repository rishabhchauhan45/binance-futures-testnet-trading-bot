# Binance Futures Testnet Trading Bot

A production-ready Python CLI application that places orders on the Binance USDT-M Futures Testnet. Designed with clean architecture, robust error handling, dependency injection, and advanced terminal UX.

---

## Project Overview

This trading bot interacts with the official Binance Futures Testnet API via a completely custom, dependency-free REST layer (using `requests`). It executes `MARKET` and `LIMIT` orders smoothly and safely. To prevent environment mismatch errors commonly seen with Binance Testnets during development, it fully supports an advanced **Dry Run Mode** using Dependency Injection.

### Features
* **Futures Trading**: Specifically targets USDT-M Futures Testnet.
* **Architecture**: SOLID principles, separated validation, injected clients.
* **Order Types**: `MARKET` and `LIMIT` orders (`BUY` and `SELL`).
* **Dry Run Mode**: A completely mirrored execution flow generating realistic mock Binance responses.
* **Robust Error Handling**: Specific exception types tracking `AuthenticationError`, `InvalidSignatureError`, etc.
* **Logging**: Extensive rotating logs capturing exact request payloads, signatures, HTTP statuses, and latencies.
* **Rich CLI**: A stunning Command Line Interface leveraging `Rich` for professional, colorful summaries.

---

## Folder Structure

```text
trading_bot/
│
├── bot/                      # Core package
│   ├── __init__.py
│   ├── client.py             # Live Binance Custom REST client
│   ├── mock_client.py        # Mock Client for Dry Run mode
│   ├── orders.py             # Order logic and data classes
│   ├── validators.py         # Argument and business logic validation
│   ├── exceptions.py         # Custom application exceptions
│   ├── config.py             # Environment configuration mapping
│   ├── logging_config.py     # Setup for standard Python logging
│   └── utils.py              # CLI Rich UI formatting helpers
│
├── logs/                     # Auto-generated log files
│   ├── bot.log
│   ├── market_order.log
│   └── limit_order.log
│
├── .env                      # Environment variables
├── cli.py                    # Main CLI Entrypoint (Injector)
└── requirements.txt          # Python dependencies
```

---

## Installation & Setup

1. **Clone the repository or navigate to the directory:**
   ```bash
   cd trading_bot
   ```

2. **Create and activate a Virtual Environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Requirements:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Setup:**
   * Create a `.env` file in the root folder.
   * Add your strictly-generated Binance Futures Testnet API credentials.
   ```env
   API_KEY=your_futures_testnet_api_key
   API_SECRET=your_futures_testnet_api_secret
   BASE_URL=https://testnet.binancefuture.com
   ```

---

## Execution Modes

The application seamlessly transitions between two modes via Dependency Injection.

### 1. Live Mode
In Live Mode, the bot securely signs payloads using HMAC SHA256 and dispatches them to the real Binance Testnet.

**Market Buy:**
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

**Limit Sell:**
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 120000
```

### 2. Dry Run Mode
If you lack a valid Testnet account or just want to validate your logic, append `--dry-run`. The `cli.py` will inject the `MockBinanceClient`. It validates inputs exactly the same, signs the exact same dummy payload (for complete log parity), and mimics a Binance success response instantly.

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001 --dry-run
```

#### Sample Output

```text
──────────────────────────
ORDER REQUEST
──────────────────────────

Symbol : BTCUSDT
Side : BUY
Type : MARKET
Quantity : 0.001

──────────────────────────
ORDER RESPONSE
──────────────────────────

Order ID : 987654321
Status : FILLED
Executed Qty : 0.001
Average Price : 108500.45

SUCCESS
```

---

## Future Improvements
* **WebSockets**: Add a WebSocket stream listener for real-time order state updates.
* **Unit Testing**: Expand Pytest coverage specifically injecting the `MockBinanceClient` into isolated services.
* **Advanced Routing**: Support STOP_MARKET and OCO order permutations.
