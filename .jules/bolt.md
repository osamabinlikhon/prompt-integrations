## 2024-05-20 - Unconditional pip install in Jupyter notebooks
**Learning:** The Jupyter notebooks in 'Anthropic 1P/' unconditionally run `!pip install anthropic`. This is a performance anti-pattern as it causes unnecessary installation overhead on every run, even if the package is already installed.
**Action:** Replace the unconditional `!pip install` with a conditional check using `importlib.util.find_spec` to ensure the installation only runs if the package is missing. This will improve notebook initialization time on subsequent runs.
