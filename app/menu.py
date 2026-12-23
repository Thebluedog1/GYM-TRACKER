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
    

def vraag_datum(vraag: str) -> str:
    """Vraagt een datum (JJJJ-MM-DD). Enter = vandaag."""
    while True:
        invoer = input(f"{vraag} (JJJJ-MM-DD, Enter = vandaag): ").strip()
        if not invoer:
            return date.today().isoformat()
        try:
            return datetime.strptime(invoer, "%Y-%m-%d").date().isoformat()
        except ValueError:
            print("Ongeldige datum.")


def kies_oefening(verbinding: sqlite3.Connection):
    """Toont alle oefeningen en laat de gebruiker er een kiezen. Geeft het id of None."""
    oefeningen = repository.alle_oefeningen(verbinding)
    if not oefeningen:
        print("Er zijn nog geen oefeningen. Voeg eerst een oefening toe.")
        return None
    for oefening in oefeningen:
        print(" ", oefening)
    oefening_id = vraag_getal("Id van de oefening: ")
    if not repository.oefening_bestaat(verbinding, oefening_id):
        print("Die oefening bestaat niet.")
        return None
    return oefening_id


# Menu-acties

def toon_trainingen(verbinding):
    trainingen = repository.alle_trainingen(verbinding)
    if not trainingen:
        print("Nog geen trainingen opgeslagen.")
    for training in trainingen:
        print(" ", training)


def zoek_oefening(verbinding):
    zoekterm = input("Zoek op naam of spiergroep: ").strip()
    resultaten = repository.zoek_oefeningen(verbinding, zoekterm)
    if not resultaten:
        print("Geen oefeningen gevonden.")
    for oefening in resultaten:
        print(" ", oefening)



def toon_voortgang(verbinding):
    oefening_id = kies_oefening(verbinding)
    if oefening_id is None:
        return
    trainingen = repository.trainingen_van_oefening(verbinding, oefening_id)
    if not trainingen:
        print("Nog geen trainingen voor deze oefening.")
        return
    for training in trainingen:
        print(" ", training)
    record = repository.persoonlijk_record(verbinding, oefening_id)
    print(f"Persoonlijk record: {record:g} kg")