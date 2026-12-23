import sqlite3
from datetime import date, datetime

from app import repository, rapport


def vraag_getal(vraag: str, type_=int, minimum=1):
    """Blijft vragen tot de gebruiker een geldig getal ingeeft."""
    while True:
        invoer = input(vraag).strip().replace(",", ".")
        try:
            waarde = type_(invoer)
        except ValueError:
            print("Ongeldige invoer, geef een getal in.")
            continue
        if waarde < minimum:
            print(f"De waarde moet minstens {minimum} zijn.")
            continue
        return waarde