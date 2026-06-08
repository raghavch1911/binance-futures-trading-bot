# Binance Futures Testnet Trading Bot

A Python-based CLI trading bot designed for Binance Futures Testnet.

The application supports Market Orders, Limit Orders, BUY/SELL operations, input validation, structured logging, retry mechanisms, automated testing, and mock trading mode for development.

---

# Features

* Market Orders
* Limit Orders
* BUY and SELL Support
* CLI Interface using Typer
* Input Validation
* Structured Logging
* Retry Mechanism
* Error Handling
* Automated Test Harness
* Mock Trading Mode
* Easy Binance Integration
* Modular Project Architecture

---

# Project Structure

```text
trading_bot/
│
├── bot/
│   ├── client.py
│   ├── config.py
│   ├── logging_config.py
│   ├── orders.py
│   ├── response_formatter.py
│   ├── utils.py
│   ├── validators.py
│   └── __init__.py
│
├── tests/
│   ├── __init__.py
│   └── test_cases.py
│
├── screenshots/
│   ├── market_order.png
│   ├── limit_order.png
│   └── test_results.png
│
├── logs/
│   └── trading.log
│
├── .gitignore
├── .env
├── cli.py
├── README.md
└── requirements.txt
```

---

# Installation

## 1. Clone Repository

```bash
git clone https://github.com/raghavch1911/binance-futures-trading-bot.git
cd binance-futures-trading-bot
```

## 2. Create Virtual Environment

```bash
python -m venv venv
```

## 3. Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

## 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Running Market Order

```bash
python cli.py --symbol BTCUSDT --side BUY --order-type MARKET --quantity 0.001
```

## Sample Output

```text
=============================================
ORDER REQUEST
=============================================
Symbol      : BTCUSDT
Side        : BUY
Order Type  : MARKET
Quantity    : 0.001
=============================================

=============================================
ORDER RESPONSE
=============================================
Order ID      : d1d368fe
Status        : FILLED
Executed Qty  : 0.001
Average Price : MARKET_PRICE
=============================================

SUCCESS: Order placed successfully
```

---

# Running Limit Order

```bash
python cli.py --symbol BTCUSDT --side SELL --order-type LIMIT --quantity 0.001 --price 105000
```

## Sample Output

```text
=============================================
ORDER REQUEST
=============================================
Symbol      : BTCUSDT
Side        : SELL
Order Type  : LIMIT
Quantity    : 0.001
Price       : 105000
=============================================

=============================================
ORDER RESPONSE
=============================================
Order ID      : 659c8fe1
Status        : NEW
Executed Qty  : 0.001
Average Price : 105000
=============================================

SUCCESS: Order placed successfully
```

---

# Running Automated Tests

```bash
python -m tests.test_cases
```

## Sample Output

```text
===== TEST RESULTS =====

[PASS] Valid BUY
[PASS] Valid SELL
[PASS] Invalid Side
[PASS] Valid MARKET
[PASS] Valid LIMIT
[PASS] Invalid Type
[PASS] Valid Quantity
[PASS] Negative Quantity
[PASS] Valid Price
[PASS] Missing Price

========================
Total Tests : 10
Passed      : 10
Failed      : 0
Success Rate: 100%
```

---

# Logging

Logs are automatically stored in:

```text
logs/trading.log
```

The application records:

* Order Requests
* Order Responses
* Validation Errors
* API Errors
* Retry Attempts
* Network Errors

---

# Mock Mode

The application currently runs in Mock Mode.

To enable real Binance Futures Testnet trading:

1. Create Binance Futures Testnet API credentials
2. Add credentials to `.env`
3. Open `bot/config.py`
4. Set:

```python
MOCK_MODE = False
```

## Development Note

The project was developed using Mock Mode because Binance Futures Testnet account creation required additional verification in my region. The Binance integration layer is fully implemented and can be enabled by providing valid API credentials and disabling Mock Mode.

---

# Test Coverage

The automated test harness validates:

* BUY Side Validation
* SELL Side Validation
* Invalid Side Handling
* MARKET Order Validation
* LIMIT Order Validation
* Invalid Order Type Handling
* Quantity Validation
* Negative Quantity Rejection
* Price Validation
* Missing Price Handling

**Total Test Cases:** 10

**Success Rate:** 100%

---

# Screenshots

## Market Order

![Market Order](screenshots/market_order.png)

---

## Limit Order

![Limit Order](screenshots/limit_order.png)

---

## Automated Test Harness

![Test Results](screenshots/test_results.png)

---

# Technologies Used

* Python 3.12
* Typer
* python-binance
* python-dotenv
* Requests

---

# Assumptions

* Binance Futures Testnet credentials are optional during development.
* Mock responses are used when real API access is unavailable.
* Only MARKET and LIMIT orders are implemented.
* Retry logic is configurable through `config.py`.

