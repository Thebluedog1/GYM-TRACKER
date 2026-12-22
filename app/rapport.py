import csv
import sqlite3
from datetime import date
from pathlib import Path


def exporteer_trainingen_csv(verbinding: sqlite3.Connection, output_map: str) -> Path:
    """Schrijft alle trainingen (met oefening en spiergroep) naar een csv-bestand."""
    map_pad = Path(output_map)
    map_pad.mkdir(parents=True, exist_ok=True)
    bestand = map_pad / f"trainingen_{date.today().isoformat()}.csv"

    rijen = verbinding.execute(
        """
        SELECT t.datum, o.naam, o.spiergroep, t.sets, t.herhalingen, t.gewicht_kg,
               t.sets * t.herhalingen * t.gewicht_kg AS volume
        FROM trainingen t
        JOIN oefeningen o ON o.id = t.oefening_id
        ORDER BY t.datum, o.naam
        """
    ).fetchall()

    with open(bestand, "w", newline="", encoding="utf-8") as f:
        schrijver = csv.writer(f, delimiter=";")
        schrijver.writerow(
            ["datum", "oefening", "spiergroep", "sets", "herhalingen", "gewicht_kg", "volume_kg"]
        )
        schrijver.writerows(rijen)

    return bestand