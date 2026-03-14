# Binance Futures Testnet Trading Bot

A Python CLI trading bot for placing orders on Binance Futures Testnet (USDT-M).

## Setup

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Get Testnet API credentials
- Go to https://testnet.binancefuture.com
- Register and generate API Key + Secret

### 3. Set environment variables

Windows (Command Prompt):
```
set BINANCE_API_KEY=your_key_here
set BINANCE_API_SECRET=your_secret_here
```

Windows (PowerShell):
```
$env:BINANCE_API_KEY="your_key_here"
$env:BINANCE_API_SECRET="your_secret_here"
```

## Usage
```bash
# Market BUY
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01

# Limit SELL
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 95000

# Stop-Limit BUY (Bonus)
python cli.py --symbol BTCUSDT --side BUY --type STOP_LIMIT --quantity 0.01 --price 85000 --stop-price 84500
```

## Project Structure
```
trading_bot/
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
├── cli.py
├── logs/
├── README.md
└── requirements.txt
```

## Assumptions
- Uses Binance Futures Testnet only
- Credentials passed via environment variables
- STOP_LIMIT is the bonus third order type
- Logs saved in logs/ folder