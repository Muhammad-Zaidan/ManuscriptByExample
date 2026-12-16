"""Pintu masuk fungsi serverless Vercel: semua permintaan diarahkan ke aplikasi FastAPI Cetakan."""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from cetakan.server import app  # noqa: E402,F401
