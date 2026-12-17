import sqlite3


def maak_verbinding(db_pad: str) -> sqlite3.Connection:
    """Opent de SQLite-database en zet foreign keys aan."""
    verbinding = sqlite3.connect(db_pad)
    verbinding.execute("PRAGMA foreign_keys = ON")
    return verbinding