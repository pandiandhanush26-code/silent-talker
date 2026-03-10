"""
Legacy entrypoint kept for backward compatibility.

The main application logic now lives in app.py. This file simply
imports the Flask application instance and runs it, so existing
commands like `python main.py` continue to work.
"""

from app import app


if __name__ == "__main__":
    app.run(debug=True)
