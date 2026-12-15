"""Entry point script for running the Bookshelf API server."""

import os

from bookshelf_api import create_app


def main() -> None:
    """Start the Flask development server using PORT and BOOKSHELF_HOST env vars."""
    host = os.environ.get("BOOKSHELF_HOST", "127.0.0.1")
    port = int(os.environ.get("PORT", "5000"))
    app = create_app()
    app.run(host=host, port=port, debug=False)


if __name__ == "__main__":
    main()
