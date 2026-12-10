"""The settings of ledger, read from environment variables.

Each setting has a default that works for development on your laptop. A
container or a server gives the real values in its environment. Secrets, such
as passwords, are never written in the code: they only come from the
environment.
"""

import os

DATABASE_URL = os.environ.get("DATABASE_URL", "sqlite:///ledger.db")

# The origins of the pages that may call the API, separated by commas.
CORS_ORIGINS = os.environ.get(
    "CORS_ORIGINS", "http://localhost:5500,http://127.0.0.1:5500"
).split(",")
