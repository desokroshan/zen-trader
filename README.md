# Robinhood Client

A simple Python client for interacting with Robinhood to buy and sell stocks.

## Prerequisites

- Python 3.6+
- Robinhood account
- Two-factor authentication (2FA) enabled on your Robinhood account (recommended)

## Installation

1. Clone this repository
2. Install the required packages:
   ```
   pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` and fill in your Robinhood credentials:
   ```
   cp .env.example .env
   ```
   Then edit `.env` and add your Robinhood username, password, and MFA code if required.

## Usage

Run the client:
```
python robinhood_client.py
```

The interactive menu will guide you through the available options:

1. **Get Stock Quote**: Check the current price of a stock
2. **Buy Stock**: Purchase a stock by symbol and dollar amount
3. **Sell Stock**: Sell a stock by symbol and quantity
4. **View Portfolio**: See your current holdings
5. **Exit**: Close the application

## Features

- Secure credential management using environment variables
- Support for two-factor authentication
- Fractional share trading
- Real-time stock quotes
- Portfolio overview

## Security Note

- Never commit your `.env` file to version control
- Consider using a dedicated API key with limited permissions in production
- Enable two-factor authentication on your Robinhood account

## License

This project is for educational purposes only. Use at your own risk.
