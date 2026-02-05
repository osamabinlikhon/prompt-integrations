## 2025-05-14 - [JSON Validation with json.tool]
**Learning:** `python3 -m json.tool` does not accept multiple files as arguments, and `find ... -exec ... +` can pass many files, leading to "unrecognized arguments" error.
**Action:** Use `find . -name "*.ipynb" -exec python3 -c "import json; json.load(open('{}'))" \;` for bulk JSON validation.

## 2025-05-14 - [Indented Pip Magics in Notebooks]
**Learning:** IPython line magics (e.g., `%pip`) cause a `SyntaxError` when indented within a Python block (like an `if` statement).
**Action:** Use `!{sys.executable} -m pip install` for indented conditional installations in Jupyter notebooks.
