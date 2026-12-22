import sqlite3

from app.models import Oefening, Training

TRAINING_SELECT = """
    SELECT t.id, t.oefening_id, o.naam, t.datum, t.sets, t.herhalingen, t.gewicht_kg
    FROM trainingen t
    JOIN oefeningen o ON o.id = t.oefening_id
"""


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


# Trainingen

def alle_trainingen(verbinding: sqlite3.Connection) -> list[Training]:
    rijen = verbinding.execute(
        TRAINING_SELECT + " ORDER BY t.datum DESC, t.id DESC"
    ).fetchall()
    return [Training(*rij) for rij in rijen]


def trainingen_van_oefening(verbinding: sqlite3.Connection, oefening_id: int) -> list[Training]:
    rijen = verbinding.execute(
        TRAINING_SELECT + " WHERE t.oefening_id = ? ORDER BY t.datum DESC",
        (oefening_id,),
    ).fetchall()
    return [Training(*rij) for rij in rijen]


def voeg_training_toe(
    verbinding: sqlite3.Connection,
    oefening_id: int,
    datum: str,
    sets: int,
    herhalingen: int,
    gewicht_kg: float,
) -> None:
    verbinding.execute(
        "INSERT INTO trainingen (oefening_id, datum, sets, herhalingen, gewicht_kg) "
        "VALUES (?, ?, ?, ?, ?)",
        (oefening_id, datum, sets, herhalingen, gewicht_kg),
    )
    verbinding.commit()


def wijzig_training(
    verbinding: sqlite3.Connection,
    training_id: int,
    sets: int,
    herhalingen: int,
    gewicht_kg: float,
) -> bool:
    """Past een bestaande training aan. Geeft False terug als het id niet bestaat."""
    cursor = verbinding.execute(
        "UPDATE trainingen SET sets = ?, herhalingen = ?, gewicht_kg = ? WHERE id = ?",
        (sets, herhalingen, gewicht_kg, training_id),
    )
    verbinding.commit()
    return cursor.rowcount > 0


def verwijder_training(verbinding: sqlite3.Connection, training_id: int) -> bool:
    cursor = verbinding.execute("DELETE FROM trainingen WHERE id = ?", (training_id,))
    verbinding.commit()
    return cursor.rowcount > 0


def persoonlijk_record(verbinding: sqlite3.Connection, oefening_id: int):
    """Zwaarste gewicht ooit getild voor een oefening (of None)."""
    rij = verbinding.execute(
        "SELECT MAX(gewicht_kg) FROM trainingen WHERE oefening_id = ?", (oefening_id,)
    ).fetchone()
    return rij[0]