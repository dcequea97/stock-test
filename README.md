# fintual-stock — Simple Portfolio Exercise

Description
-----------
This repository contains a sample solution for the exercise:

> Construct a simple Portfolio class that has a collection of Stocks. Assume each Stock has a “Current Price” method that receives the last available price. Also, the Portfolio class has a collection of “allocated” Stocks that represents the distribution of the Stocks the Portfolio is aiming (i.e. 40% META, 60% APPL). Provide a portfolio rebalance method to know which Stocks should be sold and which ones should be bought to have a balanced Portfolio based on the portfolio’s allocation. Add documentation/comments to explain your thought process and solution. Important: If you use LLMs that’s ok, but you must share the conversations.

This repository implements a `Portfolio` class, a minimal `Stock` class, and tests that verify the three required scenarios (buy, sell, balanced).

Project structure
-----------------
- `stock.py` — minimal implementation of the `Stock` class with method `current_price`
- `portfolio.py` — implementation of the `Portfolio` class with method `rebalance`
- `main.py` — small runner (example message)
- `tests/test_portfolio.py` — pytest tests (buy / sell / balanced)

The project was created using uv.

Use `uv run pytest` to run the tests.

A version of this project was also created using an LLM and can be found here:
https://github.com/dcequea97/stock-test-llm
