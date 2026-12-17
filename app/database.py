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

        CREATE TABLE IF NOT EXISTS trainingen (
            id           INTEGER PRIMARY KEY AUTOINCREMENT,
            oefening_id  INTEGER NOT NULL,
            datum        TEXT NOT NULL,
            sets         INTEGER NOT NULL,
            herhalingen  INTEGER NOT NULL,
            gewicht_kg   REAL NOT NULL,
            FOREIGN KEY (oefening_id) REFERENCES oefeningen (id)
        );
        """
    )
    verbinding.commit()