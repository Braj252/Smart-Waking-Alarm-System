import sys
import os
import importlib.util

def import_local_utils(path: str):
    spec = importlib.util.spec_from_file_location("local_utils", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


if __name__ == '__main__':
    # Import local utils module directly to avoid picking up unrelated 'app' packages
    utils_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "app", "utils.py"))
    utils = import_local_utils(utils_path)


"""
This helper script was used temporarily by the dev assistant. It's intentionally a no-op now.
Use `app.utils.generate_adjustment_plan(...)` or `app.utils.ask_and_adjust_schedule(...)`
directly from your application code to run dry-runs or to apply changes.

Per project requirements this file no longer performs any actions and should be ignored.
"""
