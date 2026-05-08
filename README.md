# Binance Futures Testnet Trading Bot

A professional Python CLI-based trading bot for Binance USDT-M Futures Testnet.

---

## Features

- MARKET Order Support
- LIMIT Order Support
- BUY and SELL functionality
- CLI-based execution
- Input validation
- Error handling
- Logging system
- Structured modular architecture

---

## Tech Stack

- Python 3
- python-binance
- argparse
- logging
- colorama

---

## Project Structure

```text
trading_bot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── logs/
│
├── cli.py
├── .env
├── requirements.txt
└── README.md
```

---

## Installation

```bash
pip install -r requirements.txt
```

---

## Configure API Keys

Create `.env`

```env
BINANCE_API_KEY=your_api_key
BINANCE_SECRET_KEY=your_secret_key
```

---

## MARKET Order Example

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

---

## LIMIT Order Example

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 90000
```

---

## Logs

Logs are stored in:

```text
logs/trading_bot.log
```

---

## Assumptions

- Binance Futures Testnet account is active
- Internet connection available
- Testnet funds available

---

## Author

Prajakta Shinde
