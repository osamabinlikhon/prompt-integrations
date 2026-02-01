## 2024-06-11 - [Conditional pip installation in notebooks]
**Learning:** Unconditional `pip install` in Jupyter notebooks adds ~1.2s - 1.6s of overhead even when requirements are satisfied. Using `importlib.util.find_spec` to check for package existence before calling pip significantly improves notebook startup time.
**Action:** Always wrap single-package `pip install` commands in notebooks with a conditional check using `importlib.util.find_spec`.
