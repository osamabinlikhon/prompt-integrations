## 2024-05-24 - [Notebook Setup Optimization]
**Learning:** Unconditional `pip install` in Jupyter notebooks is a major source of friction, taking >1s even when already installed. Using `importlib.util.find_spec` reduces this to <1ms on repeated runs.
**Action:** Always prefer conditional installation checks in Jupyter notebooks to improve user experience.
