# Application Global Variables
# Shared constants used across the add-in for unique UI element IDs.

import os

# Set to False for production. Set to True during development for verbose
# Text Command window logging.
DEBUG = False

# Derived from the add-in folder name — used to prefix all command IDs.
ADDIN_NAME = os.path.basename(os.path.dirname(__file__))
COMPANY_NAME = "SaiRev"
