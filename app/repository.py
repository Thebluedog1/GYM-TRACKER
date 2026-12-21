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


def voeg_oefening_toe(verbinding: sqlite3.Connection, naam: str, spiergroep: str) -> Oefening:
    cursor = verbinding.execute(
        "INSERT INTO oefeningen (naam, spiergroep) VALUES (?, ?)",
        (naam, spiergroep),
    )
    verbinding.commit()
    return Oefening(cursor.lastrowid, naam, spiergroep)


def oefening_bestaat(verbinding: sqlite3.Connection, oefening_id: int) -> bool:
    rij = verbinding.execute(
        "SELECT 1 FROM oefeningen WHERE id = ?", (oefening_id,)
    ).fetchone()
    return rij is not None