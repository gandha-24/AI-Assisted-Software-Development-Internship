"""Seed script containing 40 made-up books for the Book Catalogue."""

from pathlib import Path
import sqlite3

from app.db import DEFAULT_DB_PATH, get_connection, init_db

SAMPLE_BOOKS: list[tuple[str, str, str, int, float, int]] = [
    ("Echoes of Harbor Town", "Author One", "Fiction", 2018, 4.3, 1),
    ("Stars Over Iron Valley", "Author Two", "Sci-Fi", 2021, 4.7, 1),
    ("Patterns in Plain Sight", "Author Three", "Technology", 2023, 4.5, 1),
    ("The Silent Watchtower", "Author Four", "Mystery", 2016, 4.1, 0),
    ("Rivers of Northland", "Author Five", "History", 2012, 3.9, 1),
    ("Lanterns in the Mist", "Author Six", "Fantasy", 2020, 4.6, 1),
    ("Notes of a Clockmaker", "Author Seven", "Biography", 2015, 4.0, 0),
    ("Clean Queries Daily", "Author Eight", "Technology", 2024, 4.8, 1),
    ("Glass Bridges", "Author Nine", "Fiction", 2019, 3.8, 1),
    ("Orbit Seven", "Author Ten", "Sci-Fi", 2022, 4.4, 0),
    ("Footprints by the Pier", "Author Eleven", "Mystery", 2014, 3.7, 1),
    ("The Brass Compass", "Author Twelve", "Fantasy", 2017, 4.2, 1),
    ("Timber and Stone", "Author Thirteen", "History", 2009, 3.6, 1),
    ("Debugging Without Panic", "Author Fourteen", "Technology", 2025, 4.9, 1),
    ("Letters from Cedar Hill", "Author Fifteen", "Fiction", 2011, 4.0, 0),
    ("Quantum Gardens", "Author Sixteen", "Science", 2023, 4.5, 1),
    ("Shadows on Platform Nine", "Author Seventeen", "Mystery", 2020, 4.3, 1),
    ("Crown of Ash", "Author Eighteen", "Fantasy", 2013, 3.9, 0),
    ("Atlas of Small Towns", "Author Nineteen", "History", 2018, 4.1, 1),
    ("Life Along the Canal", "Author Twenty", "Biography", 2016, 3.8, 1),
    ("Signals in the Deep", "Author One", "Science", 2021, 4.4, 1),
    ("Practical Python Workflows", "Author Eight", "Technology", 2024, 4.7, 1),
    ("The Paper Mapmaker", "Author Three", "Fiction", 2005, 4.2, 0),
    ("Moonlight over Kestrel Bay", "Author Six", "Mystery", 2022, 4.5, 1),
    ("Foundations of Logic", "Author Fourteen", "Science", 2010, 4.1, 1),
    ("Chronicles of Ember", "Author Twelve", "Fantasy", 2019, 4.4, 1),
    ("Salt and Canvas", "Author Five", "History", 2015, 3.5, 0),
    ("Beyond the Relay", "Author Two", "Sci-Fi", 2024, 4.6, 1),
    ("A Quiet Workshop", "Author Seven", "Biography", 2021, 4.2, 1),
    ("Midnight Train to Oakhaven", "Author Eleven", "Mystery", 2018, 4.0, 1),
    ("Small Tables, Fast Apps", "Author Eight", "Technology", 2023, 4.6, 0),
    ("Rain on Copper Roofs", "Author Nine", "Fiction", 2017, 3.9, 1),
    ("Solar Sails", "Author Ten", "Sci-Fi", 2014, 4.0, 1),
    ("Field Guide to Moss", "Author Sixteen", "Science", 2020, 4.3, 1),
    ("The Fifth Apprentice", "Author Eighteen", "Fantasy", 2022, 4.7, 1),
    ("Bridges of Brick and Iron", "Author Thirteen", "History", 2007, 3.4, 0),
    ("Portrait of a Painter", "Author Twenty", "Biography", 2019, 4.1, 1),
    ("Code Reviews That Teach", "Author Fourteen", "Technology", 2025, 4.8, 1),
    ("The Locked Archive", "Author Four", "Mystery", 2021, 4.4, 0),
    ("Winter in Pinewood", "Author Fifteen", "Fiction", 2023, 4.5, 1),
]


def seed_books(conn: sqlite3.Connection) -> int:
    """Insert 40 made-up books if the books table is currently empty."""
    count = conn.execute("SELECT COUNT(*) FROM books").fetchone()[0]
    if count > 0:
        return 0
    conn.executemany(
        """
        INSERT INTO books (title, author, genre, year, rating, available)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        SAMPLE_BOOKS,
    )
    conn.commit()
    return len(SAMPLE_BOOKS)


def main(db_path: Path = DEFAULT_DB_PATH) -> None:
    """Initialize database schema and seed 40 sample books."""
    conn = get_connection(db_path)
    try:
        init_db(conn)
        inserted = seed_books(conn)
        total = conn.execute("SELECT COUNT(*) FROM books").fetchone()[0]
        print(f"Seeded {inserted} new book(s). Total books in catalogue: {total}.")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
