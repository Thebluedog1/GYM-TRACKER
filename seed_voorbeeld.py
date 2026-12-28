"""Vult de database met voorbeeldgegevens (handig om de applicatie te testen).

Gebruik: python seed_voorbeeld.py
"""
from app.config import laad_config
from app.database import maak_tabellen, maak_verbinding
from app import repository

OEFENINGEN = [
    ("Bench press", "borst"),
    ("Squat", "benen"),
    ("Deadlift", "rug"),
    ("Overhead press", "schouders"),
    ("Pull-up", "rug"),
]

TRAININGEN = [
    (1, "2026-11-03", 4, 8, 60),
    (1, "2026-11-10", 4, 8, 62.5),
    (1, "2026-11-17", 4, 6, 65),
    (2, "2026-11-04", 5, 5, 80),
    (2, "2026-11-11", 5, 5, 85),
    (3, "2026-11-05", 3, 5, 100),
    (3, "2026-11-12", 3, 5, 105),
    (4, "2026-11-06", 3, 10, 35),
    (5, "2026-11-07", 4, 6, 0),
]


def main():
    config = laad_config()
    verbinding = maak_verbinding(config["database"]["path"])
    maak_tabellen(verbinding)
    if repository.alle_oefeningen(verbinding):
        print("Database bevat al gegevens, niets toegevoegd.")
        return
    for naam, spiergroep in OEFENINGEN:
        repository.voeg_oefening_toe(verbinding, naam, spiergroep)
    for training in TRAININGEN:
        repository.voeg_training_toe(verbinding, *training)
    print("Voorbeeldgegevens toegevoegd.")
    verbinding.close()


if __name__ == "__main__":
    main()