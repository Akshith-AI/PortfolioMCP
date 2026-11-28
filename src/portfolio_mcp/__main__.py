"""CLI for validation, stdio, and Streamable HTTP."""
import argparse
import logging
import os
import sys
from pathlib import Path
from dotenv import load_dotenv
from .repository import ConfigurationError, PortfolioRepository
from .server import create_server

def main():
    parser = argparse.ArgumentParser(description="Public read-only portfolio MCP server")
    parser.add_argument("--validate", action="store_true", help="Validate configured JSON and exit")
    parser.add_argument("--env-file", type=Path, help="Load a specific environment file instead of ./.env")
    args = parser.parse_args()
    try:
        env_file = args.env_file if args.env_file is not None else Path.cwd() / ".env"
        if args.env_file is not None and not env_file.is_file():
            raise ConfigurationError("Specified environment file does not exist or is not a file")
        try:
            load_dotenv(env_file, override=False)
        except (OSError, UnicodeError):
            raise ConfigurationError("Cannot read environment file; check encoding and permissions") from None
        level = os.getenv("LOG_LEVEL", "INFO").upper()
        if level not in {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}:
            raise ConfigurationError("LOG_LEVEL must be DEBUG, INFO, WARNING, ERROR, or CRITICAL")
        logging.basicConfig(level=level, stream=sys.stderr)
        repo = PortfolioRepository(os.getenv("PORTFOLIO_DATA_PATH", "data/portfolio.example.json"))
        if args.validate:
            print("Portfolio configuration is valid.", file=sys.stderr)
            return
        transport = os.getenv("MCP_TRANSPORT", "stdio")
        if transport not in {"stdio", "http", "streamable-http"}:
            raise ConfigurationError("MCP_TRANSPORT must be stdio, http, or streamable-http")
        server = create_server(repo)
        if transport == "stdio":
            server.run(transport="stdio", show_banner=False, log_level=level)
        else:
            try:
                port = int(os.getenv("PORT", os.getenv("MCP_PORT", "8000")))
                if not 1 <= port <= 65535:
                    raise ValueError
            except ValueError:
                raise ConfigurationError("PORT/MCP_PORT must be an integer between 1 and 65535") from None
            from .http import serve_http
            serve_http(server, os.getenv("MCP_HOST", "127.0.0.1"), port, level)
    except ConfigurationError as exc:
        parser.exit(2, f"Configuration error: {exc}\n")

if __name__ == "__main__":
    main()
