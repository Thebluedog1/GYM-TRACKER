import sqlite3

from app.models import Oefening


# Oefeningen

def alle_oefeningen(verbinding: sqlite3.Connection) -> list[Oefening]:
    rijen = verbinding.execute(
        "SELECT id, naam, spiergroep FROM oefeningen ORDER BY naam"
    ).fetchall()
    return [Oefening(*rij) for rij in rijen]