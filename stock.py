# Class `Stock`:
# - Represents a stock with a symbol and a price.
#
# Method `current_price`:
# - Returns the current price stored in the instance.
# - If last_available_price is provided, updates the internal price with that value before returning it.
class Stock:
    def __init__(self, symbol, price, quantity=0):
        self.symbol = symbol
        self.price = price
        self.quantity = quantity

    def current_price(self, last_available_price=None) -> float:
        if last_available_price is not None:
            return last_available_price

        return self.price
    