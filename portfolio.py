from typing import List, Dict
from stock import Stock

# Class `Portfolio`:
# - Manages a collection of `Stock` instances.
class Portfolio:
    def __init__(self, target_allocations: Dict[str, float] = None):
        # evitar el uso de un dict mutable como valor por defecto
        self.stocks: List[Stock] = []
        self.target_allocations: Dict[str, float] = target_allocations or {}
        
    # To add a single stock to the portfolio
    # TODO It should avoid adding duplicates stocks based on their symbol
    def add_stock(self, stock):
        self.stocks.append(stock)
        
    # To add multiple stocks to the portfolio
    # TODO It should avoid adding duplicates stocks based on their symbol
    def add_stock_list(self, stock_list: List[Stock]):
        self.stocks.extend(stock_list)

    # To get the list of stocks in the portfolio
    def get_stocks(self):
        return self.stocks
    
    # Calculate the total holding value of the portfolio
    def total_holding(self) -> float:
        """
        Calcula el valor total del portafolio sumando
        precio actual * cantidad de cada acción.
        """
        return sum(stock.current_price() * stock.quantity for stock in self.stocks)
    
    # Print what to buy/sell to rebalance the portfolio
    def rebalance(self):
        """
        Rebalance the portfolio based on target allocations.
        """
        
        total_holdding = self.total_holding()
        if total_holdding <= 0:
            print("Portfolio is empty, cannot rebalance.")
            return []

        for stock in self.stocks:
            symbol = stock.symbol
            curr_stock_value = stock.current_price() * stock.quantity
            
            allocation = self.target_allocations.get(symbol, 0)
            
            expected_value = ( stock.price * stock.quantity ) * ( 1 + allocation )
            difference = curr_stock_value - expected_value

            if difference == 0:
                print(f"{symbol} is already balanced.")
                continue
                
            if difference > 0:
                print(f"Need to sell ${difference:.2f} of {symbol}")
                
            if difference < 0:
                print(f"Need to buy ${-difference:.2f} of {symbol}")
            