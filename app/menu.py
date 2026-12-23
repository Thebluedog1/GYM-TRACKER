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


def voeg_oefening_toe(verbinding):
    naam = input("Naam van de oefening: ").strip()
    spiergroep = input("Spiergroep: ").strip()
    if not naam or not spiergroep:
        print("Naam en spiergroep mogen niet leeg zijn.")
        return
    try:
        oefening = repository.voeg_oefening_toe(verbinding, naam, spiergroep)
    except sqlite3.IntegrityError:
        print("Die oefening bestaat al.")
        return
    print(f"Toegevoegd: {oefening}")


def voeg_training_toe(verbinding):
    oefening_id = kies_oefening(verbinding)
    if oefening_id is None:
        return
    datum = vraag_datum("Datum")
    sets = vraag_getal("Aantal sets: ")
    herhalingen = vraag_getal("Herhalingen per set: ")
    gewicht = vraag_getal("Gewicht (kg): ", type_=float, minimum=0)
    repository.voeg_training_toe(verbinding, oefening_id, datum, sets, herhalingen, gewicht)
    print("Training opgeslagen.")


def wijzig_training(verbinding):
    toon_trainingen(verbinding)
    training_id = vraag_getal("Id van de training om te wijzigen: ")
    sets = vraag_getal("Nieuw aantal sets: ")
    herhalingen = vraag_getal("Nieuwe herhalingen per set: ")
    gewicht = vraag_getal("Nieuw gewicht (kg): ", type_=float, minimum=0)
    if repository.wijzig_training(verbinding, training_id, sets, herhalingen, gewicht):
        print("Training gewijzigd.")
    else:
        print("Geen training met dat id.")


def verwijder_training(verbinding):
    toon_trainingen(verbinding)
    training_id = vraag_getal("Id van de training om te verwijderen: ")
    if repository.verwijder_training(verbinding, training_id):
        print("Training verwijderd.")
    else:
        print("Geen training met dat id.")


def exporteer_rapport(verbinding, output_map):
    bestand = rapport.exporteer_trainingen_csv(verbinding, output_map)
    print(f"Rapport opgeslagen in {bestand}")


# Hoofdmenu

MENU = """
=== Gym-tracker ===
1. Alle trainingen tonen
2. Oefening zoeken
3. Voortgang per oefening
4. Oefening toevoegen
5. Training toevoegen
6. Training wijzigen
7. Training verwijderen
8. Rapport exporteren (csv)
0. Afsluiten
"""


def start_menu(verbinding: sqlite3.Connection, rapport_map: str) -> None:
    acties = {
        "1": toon_trainingen,
        "2": zoek_oefening,
        "3": toon_voortgang,
        "4": voeg_oefening_toe,
        "5": voeg_training_toe,
        "6": wijzig_training,
        "7": verwijder_training,
        "8": lambda v: exporteer_rapport(v, rapport_map),
    }
    while True:
        print(MENU)
        keuze = input("Maak een keuze: ").strip()
        if keuze == "0":
            print("Tot de volgende training!")
            break
        actie = acties.get(keuze)
        if actie is None:
            print("Onbekende keuze.")
            continue
        actie(verbinding)