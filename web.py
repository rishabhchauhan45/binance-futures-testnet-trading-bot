from flask import Flask, render_template, request, jsonify
import logging
import os
import sys

# Add current directory to path so it can find 'bot' module
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from bot.client import BinanceFuturesClient
from bot.orders import place_market_order, place_limit_order
from bot.validators import validate_order_params
from bot.exceptions import BotException
from bot.logging_config import setup_logging

app = Flask(__name__)
setup_logging()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/trade', methods=['POST'])
def trade():
    data = request.json
    symbol = data.get('symbol', '').upper()
    side = data.get('side', '').upper()
    order_type = data.get('type', '').upper()
    
    try:
        quantity = float(data.get('quantity', 0))
    except ValueError:
        return jsonify({'error': 'Invalid quantity. Must be a number.'}), 400
        
    price = data.get('price')
    if price and str(price).strip():
        try:
            price = float(price)
        except ValueError:
            return jsonify({'error': 'Invalid price. Must be a number.'}), 400
    else:
        price = None

    try:
        # Validate order parameters using existing logic
        validate_order_params(symbol, side, order_type, quantity, price)
        
        # Initialize client (will use .env keys)
        client = BinanceFuturesClient()
        
        # Place the order
        if order_type == "MARKET":
            response = place_market_order(client, symbol, side, quantity)
        else:
            response = place_limit_order(client, symbol, side, quantity, price)
            
        return jsonify({
            'success': True,
            'order_id': response.order_id,
            'status': response.status,
            'executed_qty': response.executed_qty,
            'avg_price': response.avg_price,
            'message': response.message
        })
        
    except BotException as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        logging.error(f"Unexpected error in web route: {e}", exc_info=True)
        return jsonify({'error': 'An unexpected error occurred. Check server logs.'}), 500

if __name__ == '__main__':
    # Run the Flask app on localhost
    print("Starting Trading Bot Web Interface at: http://127.0.0.1:5000/")
    app.run(host='127.0.0.1', port=5000, debug=False)
