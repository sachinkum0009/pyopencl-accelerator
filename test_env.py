"""
test env vars
"""

import os

gpu = os.getenv("GPU", 0)

print(f"gpu env : {gpu}")
