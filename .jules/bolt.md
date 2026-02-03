## 2025-05-14 - Unconditional pip install in notebooks
**Learning:** Unconditional `pip install` in Jupyter notebooks adds significant overhead (~1.5s) on every run even if the package is already installed. Using `importlib.util.find_spec` to check for the package first reduces this overhead to nearly zero.
**Action:** Use conditional checks for package installations in notebooks across the repository.

## 2025-05-14 - Indented Magic Commands in Notebooks
**Learning:** IPython line magics (e.g., `%pip`) are only parsed at the start of a line. When indented within a Python block (like an `if` statement), they cause a `SyntaxError`.
**Action:** Use `!{sys.executable} -m pip install` for indented conditional installations instead of `%pip`.
