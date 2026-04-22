#!/usr/bin/env python3
"""
Binance Futures Testnet Trading Bot
CLI for placing market and limit orders
"""

import argparse
import sys
import os
from dotenv import load_dotenv

# Load environment variables from .env file if exists
load_dotenv()

from bot.orders import OrderManager
from bot.logging_config import setup_logging

# Setup logging
logger = setup_logging()

def print_order_result(order_result):
    """Pretty print order results"""
    print("\n" + "="*50)
    print("📊 ORDER RESPONSE")
    print("="*50)
    print(f"✅ Order ID:     {order_result['orderId']}")
    print(f"📈 Status:       {order_result['status']}")
    print(f"📦 Original Qty: {order_result['origQty']}")
    print(f"✅ Executed Qty: {order_result['executedQty']}")
    if order_result['avgPrice'] != 'N/A':
        print(f"💰 Avg Price:    {order_result['avgPrice']}")
    if order_result['price'] != '0':
        print(f"💲 Limit Price:  {order_result['price']}")
    print(f"🔄 Side:         {order_result['side']}")
    print(f"📝 Type:         {order_result['type']}")
    print("="*50)
    print("✅ ORDER PLACED SUCCESSFULLY!\n")

def main():
    """Main CLI entry point"""
    
    parser = argparse.ArgumentParser(
        description='Binance Futures Testnet Trading Bot',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Market BUY order
  python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
  
  # Market SELL order
  python cli.py --symbol ETHUSDT --side SELL --type MARKET --quantity 0.01
  
  # Limit BUY order
  python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 40000
  
  # Limit SELL order
  python cli.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.01 --price 3000
        """
    )
    
    # Required arguments
    parser.add_argument('--symbol', required=True, 
                       help='Trading pair (e.g., BTCUSDT, ETHUSDT)')
    parser.add_argument('--side', required=True, choices=['BUY', 'SELL'],
                       help='Order side: BUY or SELL')
    parser.add_argument('--type', required=True, choices=['MARKET', 'LIMIT'],
                       help='Order type: MARKET or LIMIT')
    parser.add_argument('--quantity', required=True, type=float,
                       help='Order quantity (e.g., 0.001 for BTC)')
    
    # Optional arguments
    parser.add_argument('--price', type=float,
                       help='Price for LIMIT orders (required for LIMIT type)')
    
    # API credentials (can also use environment variables)
    parser.add_argument('--api-key', 
                       default=os.getenv('BINANCE_API_KEY'),
                       help='Binance API Key (or set BINANCE_API_KEY env var)')
    parser.add_argument('--api-secret',
                       default=os.getenv('BINANCE_API_SECRET'),
                       help='Binance API Secret (or set BINANCE_API_SECRET env var)')
    
    args = parser.parse_args()
    
    # Validate API credentials
    if not args.api_key or not args.api_secret:
        logger.error("API credentials missing!")
        print("\n❌ ERROR: API credentials required!")
        print("\nOption 1: Set environment variables")
        print("  export BINANCE_API_KEY='your_key'")
        print("  export BINANCE_API_SECRET='your_secret'")
        print("\nOption 2: Create .env file with:")
        print("  BINANCE_API_KEY=your_key")
        print("  BINANCE_API_SECRET=your_secret")
        print("\nOption 3: Pass via command line:")
        print("  python cli.py --api-key KEY --api-secret SECRET ...")
        sys.exit(1)
    
    # Validate price for limit orders
    if args.type == 'LIMIT' and not args.price:
        logger.error("Price required for LIMIT orders")
        print("\n❌ ERROR: --price is required for LIMIT orders")
        print("Example: python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 40000")
        sys.exit(1)
    
    try:
        # Initialize order manager
        logger.info("Initializing trading bot...")
        order_manager = OrderManager(args.api_key, args.api_secret)
        
        # Display account balance
        try:
            balance = order_manager.client.get_account_balance()
            print(f"\n💰 Account Balance: {balance} USDT\n")
        except Exception as e:
            logger.warning(f"Could not fetch balance: {e}")
        
        # Place order
        logger.info(f"Processing order: {args.side} {args.quantity} {args.symbol}")
        
        order_result = order_manager.place_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price
        )
        
        # Print results
        print_order_result(order_result)
        
    except ValueError as e:
        logger.error(f"Validation Error: {e}")
        print(f"\n❌ Validation Error: {e}\n")
        sys.exit(1)
    except Exception as e:
        logger.error(f"Failed to place order: {e}")
        print(f"\n❌ Failed to place order: {e}\n")
        print("Check trading_bot.log for details")
        sys.exit(1)

if __name__ == '__main__':
    main()