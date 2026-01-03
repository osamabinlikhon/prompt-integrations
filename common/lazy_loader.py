# Bolt ⚡: This module provides a generic lazy-loader for performance optimization.
# It can be used to defer the loading of expensive resources until they are accessed.

import json
import os
import sys

class LazyLoader:
    def __init__(self, module_name, module_file, json_filename='hints.json'):
        self._module_name = module_name
        self._module_file = module_file
        self._json_filename = json_filename
        self._data = None
        # Mimic a real module by setting the __file__ attribute.
        self.__file__ = module_file

    @property
    def data(self):
        if self._data is None:
            # Construct the full path to the JSON file using the stored module file path.
            dir_path = os.path.dirname(os.path.realpath(self._module_file))
            json_path = os.path.join(dir_path, self._json_filename)
            with open(json_path, 'r') as f:
                self._data = json.load(f)
        return self._data

    def __getattr__(self, name):
        # This method is called when an attribute is accessed that is not found
        # in the object's dictionary. We use it to load data on demand.
        if name in self.data:
            # Once loaded, we also set it as an attribute on the instance
            # to speed up subsequent accesses.
            setattr(self, name, self.data[name])
            return self.data[name]
        raise AttributeError(f"'{self.__class__.__name__}' object has no attribute '{name}'")

def lazy_load_module(module_name, json_filename='hints.json'):
    """
    Replaces a module with a lazy-loading placeholder.

    Args:
        module_name (str): The name of the module to be replaced (e.g., __name__).
        json_filename (str): The name of the JSON file to load data from.
    """
    # Before replacing the module, we grab its original __file__ path.
    original_module = sys.modules[module_name]
    loader = LazyLoader(module_name, original_module.__file__, json_filename)
    sys.modules[module_name] = loader
