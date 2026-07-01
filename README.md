# Binance Futures Testnet Trading Bot

A Python CLI application that places **MARKET** and **LIMIT** orders on the **Binance USDT-M Futures Testnet**. The project is built with a clean, modular architecture, input validation, logging, and robust error handling.

---

## Features

- Place **MARKET** orders
- Place **LIMIT** orders
- Supports both **BUY** and **SELL**
- Command-line interface using `argparse`
- Input validation for all user inputs
- Structured logging to both console and log file
- Exception handling for validation, API, and network errors
- Modular project structure (client, orders, validators, logging)
- Enhanced CLI output using **Rich**

---

## Project Structure

```text
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── config.py
│   ├── exceptions.py
│   ├── logging_config.py
│   ├── orders.py
│   └── validators.py
│
├── logs/
│   └── trading.log
│
├── .env
├── .env.example
├── .gitignore
├── cli.py
├── test_connection.py
├── requirements.txt
└── README.md
```

---

## Requirements

- Python 3.10+
- Binance Futures Testnet Account
- Binance Futures Testnet API Key & Secret

---

## Installation

Clone the repository:

```bash
git clone https://github.com/Darsh0100/binance-futures-trading-bot.git
```

Move into the project directory:

```bash
cd trading_bot
```

Create a virtual environment:

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root.

```env
API_KEY=YOUR_API_KEY
API_SECRET=YOUR_API_SECRET
BASE_URL=https://testnet.binancefuture.com
```

---

## Run a MARKET Order

```bash
python cli.py \
--symbol BTCUSDT \
--side BUY \
--type MARKET \
--quantity 0.001
```

---

## Run a LIMIT Order

```bash
python cli.py \
--symbol BTCUSDT \
--side SELL \
--type LIMIT \
--quantity 0.001 \
--price 110000
```

---

## Logging

Application logs are automatically stored in:

```text
logs/trading.log
```

The log file records:

- Order requests
- Order responses
- Validation errors
- Binance API errors
- Unexpected exceptions

---

## Error Handling

The application handles:

- Invalid trading symbol
- Invalid order side
- Invalid order type
- Invalid quantity
- Missing or invalid price for LIMIT orders
- Missing API credentials
- Binance API errors
- Network and unexpected exceptions

---

## Assumptions

- Binance Futures Testnet is available and accessible.
- Valid API credentials are configured in the `.env` file.
- Users have sufficient testnet balance to place orders.

---

## Tech Stack

- Python 3
- Binance Futures Connector
- python-dotenv
- Rich
- argparse

---

## Author

Developed as part of the Python Developer Application Task.
