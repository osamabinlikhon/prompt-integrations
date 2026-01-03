# BOLT'S JOURNAL - CRITICAL LEARNINGS ONLY
## 2024-07-25 - Python Lazy Loader Recursion
**Learning:** When implementing a lazy-loading module in Python by replacing `sys.modules[__name__]` with a custom class instance, a `RecursionError` can occur if the lazy loader's `__getattr__` method inadvertently triggers itself. This happened when the loader tried to access `module.__file__` to find the path to its data file, but since the module had been replaced by the loader instance, the access was intercepted by `__getattr__`, creating an infinite loop.

**Action:** To prevent this, the original module's `__file__` path must be captured *before* replacing the module in `sys.modules`. The path should be passed to the lazy loader's constructor and stored as an instance attribute. This allows the loader to locate its data file without triggering its own `__getattr__` method.
