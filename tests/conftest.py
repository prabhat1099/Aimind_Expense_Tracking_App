import os
import sys

'''project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))

#print("**PROJECT ROOT: ", project_root)
sys.path.insert(0, project_root)
#print(sys.path)'''

# -- or

# Get project root directory (one level above "tests")
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

# Add project root to sys.path so Python can import backend, config, etc.
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)