#!/usr/bin/env python3
import argparse
import os
import sys
from bot.logging_config import setup_logging
from bot.client import BinanceClient
from bot.orders import place_order

def get_credentials():
    api_key = os.environ.get("BINANCE_API_KEY", "")
    api_secret = os.environ.get("BINANCE_API_SECRET", "")
    if not api_key or not api_secret:
        print("ERROR: Set BINANCE_API_KEY and BINANCE_API_SECRET environment variables first.")
        sys.exit(1)
    return api_key, api_secret

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    parser.add_argument("--symbol",     required=True, help="e.g. BTCUSDT")
    parser.add_argument("--side",       required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type",       required=True, dest="order_type", choices=["MARKET", "LIMIT", "STOP_LIMIT"])
    parser.add_argument("--quantity",   required=True)
    parser.add_argument("--price",      default=None)
    parser.add_argument("--stop-price", default=None, dest="stop_price")
    parser.add_argument("--log-level",  default="INFO", choices=["DEBUG", "INFO", "WARNING", "ERROR"])
    args = parser.parse_args()

    setup_logging(args.log_level)
    api_key, api_secret = get_credentials()
    client = BinanceClient(api_key, api_secret)

    if not client.test_connectivity():
        print("ERROR: Cannot reach Binance Testnet.")
        sys.exit(1)

    try:
        place_order(client, args.symbol, args.side, args.order_type,
                    args.quantity, args.price, args.stop_price)
    except ValueError as e:
        print(f"\n   Validation Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n    Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()