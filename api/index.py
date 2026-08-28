"""
Vercel Serverless Function Entry Point
Routes all requests through the Flask application
"""
import os
import sys
from pathlib import Path

# Add parent directory to path so we can import app module
sys.path.insert(0, str(Path(__file__).parent.parent))

# Set Flask environment
os.environ.setdefault('FLASK_ENV', 'production')

from app import create_app

# Vercel imports this module and looks for the Flask WSGI application.
app = create_app(os.environ.get('FLASK_ENV', 'production'))
application = app

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=False)
