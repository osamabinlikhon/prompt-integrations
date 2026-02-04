## 2025-05-14 - [Unconditional pip install in notebooks]
**Learning:** Unconditional `!pip install` or `%pip install` in Jupyter notebooks adds a significant delay (~1.5s) even when requirements are satisfied. Conditional installation using `importlib.util.find_spec` reduces this to < 1ms.
**Action:** Always wrap `pip install` commands for individual packages in a conditional check in Jupyter notebooks.
