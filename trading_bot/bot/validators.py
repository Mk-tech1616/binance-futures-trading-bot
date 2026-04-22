import logging

logger = logging.getLogger('trading_bot')

def validate_order_params(symbol, side, order_type, quantity, price=None):
    """Validate order parameters before sending to exchange"""
    
    # Validate symbol
    if not symbol or not isinstance(symbol, str):
        raise ValueError("Symbol must be a non-empty string")
    if not symbol.endswith('USDT'):
        logger.warning(f"Symbol {symbol} doesn't end with USDT - make sure this is a USDT-M pair")
    
    # Validate side
    if side.upper() not in ['BUY', 'SELL']:
        raise ValueError("Side must be either 'BUY' or 'SELL'")
    
    # Validate order type
    if order_type.upper() not in ['MARKET', 'LIMIT']:
        raise ValueError("Order type must be either 'MARKET' or 'LIMIT'")
    
    # Validate quantity
    try:
        quantity = float(quantity)
        if quantity <= 0:
            raise ValueError("Quantity must be greater than 0")
        # Basic precision check - most pairs need at least 0.001
        if quantity < 0.001:
            logger.warning(f"Quantity {quantity} is very small - may be below minimum order size")
    except (TypeError, ValueError):
        raise ValueError(f"Invalid quantity: {quantity}. Must be a positive number")
    
    # Validate price for limit orders
    if order_type.upper() == 'LIMIT':
        if price is None:
            raise ValueError("Price is required for LIMIT orders")
        try:
            price = float(price)
            if price <= 0:
                raise ValueError("Price must be greater than 0")
        except (TypeError, ValueError):
            raise ValueError(f"Invalid price: {price}. Must be a positive number")
    
    logger.info(f"Validation passed for order: {side} {quantity} {symbol} {order_type}")
    return True