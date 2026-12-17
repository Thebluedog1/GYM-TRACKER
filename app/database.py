import sqlite3


def maak_verbinding(db_pad: str) -> sqlite3.Connection:
    """Opent de SQLite-database en zet foreign keys aan."""
    verbinding = sqlite3.connect(db_pad)
    verbinding.execute("PRAGMA foreign_keys = ON")
    return verbinding



def maak_tabellen(verbinding: sqlite3.Connection) -> None:
    """Maakt de tabellen aan als ze nog niet bestaan."""
    verbinding.executescript(
        """
        CREATE TABLE IF NOT EXISTS oefeningen (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            naam        TEXT NOT NULL UNIQUE,
            spiergroep  TEXT NOT NULL
        );
        """
    )
    verbinding.commit()