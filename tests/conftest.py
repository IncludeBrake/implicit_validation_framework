import sys
import os

# Add the project's root directory to the Python path
# so that we can import modules from the 'core' directory.
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
