# Bolt ⚡: This module has been optimized for performance.
# Hints are now loaded lazily from hints.json to reduce initial memory usage.
import sys
import os

# We need to add the parent directory to the path to find the `common` module.
# This is a bit of a hack, but it's necessary for the current directory structure.
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from common.lazy_loader import lazy_load_module

lazy_load_module(__name__)
