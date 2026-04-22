from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceOrderException
from binance.enums import *
import logging

logger = logging.getLogger('trading_bot')

class BinanceFuturesClient:
    """Wrapper for Binance Futures Testnet API"""
    
    def __init__(self, api_key, api_secret):
        """Initialize the Binance client with testnet endpoints"""
        self.api_key = api_key
        self.api_secret = api_secret
        
        # Initialize client with testnet futures
        self.client = Client(api_key, api_secret, testnet=True)
        
        # Override base URL for futures testnet
        self.client.API_URL = 'https://testnet.binancefuture.com/api'
        
        # Test connection
        try:
            self.client.futures_ping()
            logger.info("Successfully connected to Binance Futures Testnet")
        except Exception as e:
            logger.error(f"Failed to connect to Binance Futures Testnet: {e}")
            raise
    
    def get_account_balance(self):
        """Get USDT balance from futures account"""
        try:
            account_info = self.client.futures_account()
            for asset in account_info['assets']:
                if asset['asset'] == 'USDT':
                    balance = float(asset['walletBalance'])
                    logger.info(f"USDT Balance: {balance}")
                    return balance
            return 0
        except BinanceAPIException as e:
            logger.error(f"API Error getting balance: {e}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error getting balance: {e}")
            raise
    
    def place_market_order(self, symbol, side, quantity):
        """Place a market order on futures testnet"""
        try:
            logger.info(f"Placing MARKET {side} order: {quantity} {symbol}")
            
            # Convert side to Binance format
            binance_side = SIDE_BUY if side.upper() == 'BUY' else SIDE_SELL
            
            # Place order
            order = self.client.futures_create_order(
                symbol=symbol.upper(),
                side=binance_side,
                type=ORDER_TYPE_MARKET,
                quantity=quantity,
                reduceOnly=False,
                newOrderRespType='RESULT'
)
            
            logger.info(f"Order placed successfully: {order}")
            return order
            
        except BinanceAPIException as e:
            logger.error(f"Binance API Error: {e}")
            raise
        except BinanceOrderException as e:
            logger.error(f"Order Error: {e}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error placing market order: {e}")
            raise
    
    def place_limit_order(self, symbol, side, quantity, price):
        """Place a limit order on futures testnet"""
        try:
            logger.info(f"Placing LIMIT {side} order: {quantity} {symbol} @ {price}")
            
            # Convert side to Binance format
            binance_side = SIDE_BUY if side.upper() == 'BUY' else SIDE_SELL
            
            # Place order
            order = self.client.futures_create_order(
                symbol=symbol.upper(),
                side=binance_side,
                type=ORDER_TYPE_LIMIT,
                timeInForce='GTC',  # Good Till Cancelled
                quantity=quantity,
                price=price
            )
            
            logger.info(f"Order placed successfully: {order}")
            return order
            
        except BinanceAPIException as e:
            logger.error(f"Binance API Error: {e}")
            raise
        except BinanceOrderException as e:
            logger.error(f"Order Error: {e}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error placing limit order: {e}")
            raise