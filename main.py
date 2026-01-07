"""
FastAPI entry point for deploying the multi-tool agent to Cloud Run.
"""
import os
import uvicorn
from fastapi import FastAPI
from google.adk.cli.fast_api import get_fast_api_app

# Get the directory where main.py is located
AGENT_DIR = os.path.dirname(os.path.abspath(__file__))

# Session service URI (using SQLite for simplicity)
# For production, consider using Cloud SQL or another managed database
SESSION_SERVICE_URI = "sqlite+aiosqlite:///./sessions.db"

# Allowed origins for CORS
ALLOWED_ORIGINS = ["*"]  # Adjust this for production to specific domains

# Set web=True to serve the ADK web interface
SERVE_WEB_INTERFACE = True

# Create the FastAPI app using ADK's helper function
app: FastAPI = get_fast_api_app(
    agents_dir=AGENT_DIR,
    session_service_uri=SESSION_SERVICE_URI,
    allow_origins=ALLOWED_ORIGINS,
    web=SERVE_WEB_INTERFACE,
)

if __name__ == "__main__":
    # Use the PORT environment variable provided by Cloud Run, defaulting to 8080
    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))

