import sqlite3

from app.models import Oefening


# Oefeningen

def alle_oefeningen(verbinding: sqlite3.Connection) -> list[Oefening]:
    rijen = verbinding.execute(
        "SELECT id, naam, spiergroep FROM oefeningen ORDER BY naam"
    ).fetchall()
    return [Oefening(*rij) for rij in rijen]


def zoek_oefeningen(verbinding: sqlite3.Connection, zoekterm: str) -> list[Oefening]:
    rijen = verbinding.execute(
        "SELECT id, naam, spiergroep FROM oefeningen "
        "WHERE naam LIKE ? OR spiergroep LIKE ? ORDER BY naam",
        (f"%{zoekterm}%", f"%{zoekterm}%"),
    ).fetchall()
    return [Oefening(*rij) for rij in rijen]