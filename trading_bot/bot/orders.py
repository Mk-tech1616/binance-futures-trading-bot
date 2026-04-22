from bot.client import BinanceFuturesClient
from bot.validators import validate_order_params
import logging

logger = logging.getLogger('trading_bot')

class OrderManager:
    """Handle order placement and management"""
    
    def __init__(self, api_key, api_secret):
        """Initialize with Binance client"""
        self.client = BinanceFuturesClient(api_key, api_secret)
    
    def place_order(self, symbol, side, order_type, quantity, price=None):
        """Place an order after validation"""
        
        # Validate parameters
        validate_order_params(symbol, side, order_type, quantity, price)
        
        # Log order request
        logger.info(f"Order Request: {side} {order_type} {quantity} {symbol}" + 
                   (f" @ {price}" if price else ""))
        
        # Place order based on type
        if order_type.upper() == 'MARKET':
            order = self.client.place_market_order(symbol, side, quantity)
        elif order_type.upper() == 'LIMIT':
            if price is None:
                raise ValueError("Price required for LIMIT order")
            order = self.client.place_limit_order(symbol, side, quantity, price)
        else:
            raise ValueError(f"Unsupported order type: {order_type}")
        
        # Format response for display
        result = {
            'orderId': order.get('orderId'),
            'status': order.get('status'),
            'executedQty': order.get('executedQty', '0'),
            'origQty': order.get('origQty'),
            'price': order.get('price'),
            'avgPrice': order.get('avgPrice', 'N/A'),
            'side': side,
            'type': order_type
        }
        
        logger.info(f"Order Response: {result}")
        return result