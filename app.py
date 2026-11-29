"""
Entrypoint alias so both `uvicorn app:app` and `uvicorn main:app` work seamlessly on Render.
"""

from main import app  # noqa: F401
