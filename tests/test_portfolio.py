import os
import sys
import pytest

# Ensure the project root directory is in sys.path so that
# `from portfolio import Portfolio` works when pytest is run from
# outside the package.
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from portfolio import Portfolio
from stock import Stock


def make_stock(symbol: str, price: float, quantity: float) -> Stock:
    s = Stock(symbol, price)
    # the Stock class in this project does not define quantity in the constructor,
    # so we add it dynamically for the tests
    s.quantity = quantity
    return s


def test_rebalance_needs_buy(capsys):
    # stock is worth 100 * 10 = 1000, target allocation +10% -> expected 1100 -> need to buy 100
    p = Portfolio(target_allocations={"AAPL": 0.10})
    s = make_stock("AAPL", 100.0, 10)
    p.add_stock(s)

    p.rebalance()
    captured = capsys.readouterr()
    assert "Need to buy $100.00 of AAPL" in captured.out


def test_rebalance_needs_sell(capsys):
    # stock is worth 200 * 5 = 1000, target allocation -20% -> expected 800 -> need to sell 200
    p = Portfolio(target_allocations={"MSFT": -0.20})
    s = make_stock("MSFT", 200.0, 5)
    p.add_stock(s)

    p.rebalance()
    captured = capsys.readouterr()
    assert "Need to sell $200.00 of MSFT" in captured.out


def test_rebalance_balanced(capsys):
    # allocation 0 -> already balanced
    p = Portfolio(target_allocations={"GOOG": 0.0})
    s = make_stock("GOOG", 50.0, 2)
    p.add_stock(s)

    p.rebalance()
    captured = capsys.readouterr()
    assert "GOOG is already balanced." in captured.out
