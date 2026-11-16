"""Vercel production entrypoint for the FastAPI service."""

from src.mcp_server.rest_api import create_app

app = create_app()
