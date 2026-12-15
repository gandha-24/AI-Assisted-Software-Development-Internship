"""Run the Book Catalogue Flask server locally."""

import os

from app.app import create_app


def main() -> None:
    host = os.environ.get("CATALOGUE_HOST", "127.0.0.1")
    port = int(os.environ.get("PORT", "5000"))
    app = create_app()
    app.run(host=host, port=port, debug=False)


if __name__ == "__main__":
    main()
