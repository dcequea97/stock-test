# fintual-stock — Ejercicio de Portfolio simple

Descripción
------------
Este repositorio contiene una solución de ejemplo para el ejercicio:

> Construct a simple Portfolio class that has a collection of Stocks. Assume each Stock has a “Current Price” method that receives the last available price. Also, the Portfolio class has a collection of “allocated” Stocks tha# fintual-stock — Ejercicio de Portfolio simple

Descripción
------------
Este repositorio contiene una solución de ejemplo para el ejercicio:

> Construct a simple Portfolio class that has a collection of Stocks. Assume each Stock has a “Current Price” method that receives the last available price. Also, the Portfolio class has a collection of “allocated” Stocks that represents the distribution of the Stocks the Portfolio is aiming (i.e. 40% META, 60% APPL). Provide a portfolio rebalance method to know which Stocks should be sold and which ones should be bought to have a balanced Portfolio based on the portfolio’s allocation. Add documentation/comments to understand your thinking process and solution. Important: If you use LLMs that’s ok, but you must share the conversations.

En este repositorio se implementa una clase `Portfolio`, una clase `Stock` mínima y tests que verifican los tres escenarios indicados (comprar, vender, balanceado).

Estructura del proyecto
-----------------------
- `stock.py` — implementación mínima de la clase `Stock` con método `current_price`
- `portfolio.py` — implementación de la clase `Portfolio` con método `rebalance`
- `main.py` — pequeño runner (mensaje de ejemplo)
- `tests/test_portfolio.py` — pruebas con pytest (comprar / vender / balanceado)t represents the distribution of the Stocks the Portfolio is aiming (i.e. 40% META, 60% APPL). Provide a portfolio rebalance method to know which Stocks should be sold and which ones should be bought to have a balanced Portfolio based on the portfolio’s allocation. Add documentation/comments to understand your thinking process and solution. Important: If you use LLMs that’s ok, but you must share the conversations.

En este repositorio se implementa una clase `Portfolio`, una clase `Stock` mínima y tests

Para la creación del proyecto se utilizó uv.

Usar uv run pytest para ejecutar los tests.

Se realizó una versión de este proyecto usando un LLM, la cual puede encontrarse aquí:
https://github.com/dcequea97/stock-test-llm
