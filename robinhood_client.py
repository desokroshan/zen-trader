import os
import sys
from typing import Optional, Dict, Any
import robin_stocks as rs
from dotenv import load_dotenv

class RobinhoodClient:
    """A simple Robinhood client for buying and selling stocks."""
    
    def __init__(self):
        """Initialize the Robinhood client and log in."""
        load_dotenv()
        self.username = os.getenv('ROBINHOOD_USERNAME')
        self.password = os.getenv('ROBINHOOD_PASSWORD')
        self.mfa_code = os.getenv('MFA_CODE')
        
        if not all([self.username, self.password]):
            raise ValueError("Please set ROBINHOOD_USERNAME and ROBINHOOD_PASSWORD in .env file")
        
        try:
            if self.mfa_code:
                login = rs.login(
                    username=self.username,
                    password=self.password,
                    mfa_code=self.mfa_code
                )
            else:
                login = rs.login(
                    username=self.username,
                    password=self.password
                )
            
            if not login:
                raise Exception("Failed to log in to Robinhood")
                
        except Exception as e:
            print(f"Error logging in: {str(e)}")
            sys.exit(1)
    
    def buy_stock(self, symbol: str, amount_in_dollars: float) -> Dict[str, Any]:
        """
        Buy a stock by symbol with a specified dollar amount.
        
        Args:
            symbol: Stock symbol (e.g., 'AAPL')
            amount_in_dollars: Amount in dollars to invest
            
        Returns:
            Dictionary containing order details
        """
        try:
            return rs.orders.order_buy_fractional_by_price(
                symbol=symbol.upper(),
                amountInDollars=amount_in_dollars
            )
        except Exception as e:
            return {"error": f"Failed to place buy order: {str(e)}"}
    
    def sell_stock(self, symbol: str, quantity: float) -> Dict[str, Any]:
        """
        Sell a stock by symbol and quantity.
        
        Args:
            symbol: Stock symbol (e.g., 'AAPL')
            quantity: Number of shares to sell
            
        Returns:
            Dictionary containing order details
        """
        try:
            return rs.orders.order_sell_fractional_by_quantity(
                symbol=symbol.upper(),
                quantity=quantity
            )
        except Exception as e:
            return {"error": f"Failed to place sell order: {str(e)}"}
    
    def get_quote(self, symbol: str) -> Dict[str, Any]:
        """
        Get current quote for a stock.
        
        Args:
            symbol: Stock symbol (e.g., 'AAPL')
            
        Returns:
            Dictionary containing stock quote information
        """
        try:
            return rs.stocks.get_latest_price(symbol.upper(), includeExtendedHours=True)
        except Exception as e:
            return {"error": f"Failed to get quote: {str(e)}"}
    
    def get_portfolio(self) -> Dict[str, Any]:
        """
        Get current portfolio information.
        
        Returns:
            Dictionary containing portfolio information
        """
        try:
            return rs.account.build_holdings()
        except Exception as e:
            return {"error": f"Failed to get portfolio: {str(e)}"}


def main():
    """Example usage of the RobinhoodClient."""
    client = RobinhoodClient()
    
    while True:
        print("\nRobinhood Client")
        print("1. Get Stock Quote")
        print("2. Buy Stock")
        print("3. Sell Stock")
        print("4. View Portfolio")
        print("5. Exit")
        
        choice = input("Enter your choice (1-5): ")
        
        if choice == '1':
            symbol = input("Enter stock symbol: ")
            quote = client.get_quote(symbol)
            print(f"Current price of {symbol.upper()}: {quote}")
            
        elif choice == '2':
            symbol = input("Enter stock symbol to buy: ")
            amount = float(input("Enter amount in USD: "))
            result = client.buy_stock(symbol, amount)
            print("Order details:", result)
            
        elif choice == '3':
            symbol = input("Enter stock symbol to sell: ")
            quantity = float(input("Enter quantity to sell: "))
            result = client.sell_stock(symbol, quantity)
            print("Order details:", result)
            
        elif choice == '4':
            portfolio = client.get_portfolio()
            print("\nCurrent Portfolio:")
            for symbol, data in portfolio.items():
                print(f"{symbol}: {data}")
                
        elif choice == '5':
            print("Exiting...")
            break
            
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
