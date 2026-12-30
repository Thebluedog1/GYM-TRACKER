# Gym-tracker

Een command line-applicatie om je krachttraining bij te houden. Oefeningen en
trainingen worden bewaard in een SQLite-database. Je kan je trainingen opzoeken,
je voortgang per oefening bekijken, gegevens toevoegen of wijzigen en een
rapport als csv exporteren.

Gemaakt als opdracht voor Hogeschool VIVES (Toegepaste Informatica).

## Functionaliteiten

- Alle trainingen tonen (nieuwste eerst)
- Oefeningen zoeken op naam of spiergroep
- Voortgang per oefening bekijken, inclusief persoonlijk record
- Oefeningen en trainingen toevoegen
- Trainingen wijzigen of verwijderen
- Rapport exporteren naar csv (te openen in Excel)

## Projectstructuur

```
gym-tracker/
├── main.py                 # startpunt
├── seed_voorbeeld.py       # vult de database met voorbeeldgegevens
├── config.example.ini      # voorbeeld van het instellingenbestand
├── requirements.txt
└── app/
    ├── config.py           # leest config.ini
    ├── database.py         # verbinding en tabellen
    ├── models.py           # klassen Oefening en Training
    ├── repository.py       # alle SQL-queries
    ├── rapport.py          # csv-export
    └── menu.py             # interactie via de terminal
```

## Database

De database bevat twee tabellen:

| Tabel         | Kolommen                                                         |
|---------------|------------------------------------------------------------------|
| `oefeningen`  | `id`, `naam` (uniek), `spiergroep`                               |
| `trainingen`  | `id`, `oefening_id` (foreign key), `datum`, `sets`, `herhalingen`, `gewicht_kg` |

De tabellen worden automatisch aangemaakt bij de eerste start. Het
databasebestand zelf zit niet in de repository (`*.db` staat in `.gitignore`).
Een voorbeelddatabase met voorbeeldgegevens wordt apart ingeleverd via Toledo.

## Installatie

1. Kloon de repository en ga naar de map:
   ```
   git clone https://github.com/Thebluedog1/GYM-TRACKER
   cd gym-tracker
   ```
2. Maak een virtuele omgeving en activeer ze:
   ```
   python -m venv venv
   venv\Scripts\activate          # Windows
   source venv/bin/activate       # Mac/Linux
   ```
3. Installeer de packages:
   ```
   pip install -r requirements.txt
   ```
   (De applicatie gebruikt enkel de standaardbibliotheek, dus er worden geen extra packages geïnstalleerd.)

## Configuratie

Het instellingenbestand `config.ini` zit **niet** in de repository. Kopieer het voorbeeld:

```
copy config.example.ini config.ini      # Windows
cp config.example.ini config.ini        # Mac/Linux
```

Opbouw van `config.ini`:

```ini
[database]
path = gym.db

[rapport]
output_folder = rapporten
```

| Sectie       | Sleutel         | Betekenis                                                        |
|--------------|-----------------|------------------------------------------------------------------|
| `[database]` | `path`          | Locatie van het SQLite-bestand. Wordt aangemaakt als het niet bestaat. |
| `[rapport]`  | `output_folder` | Map waarin de csv-rapporten komen. Wordt aangemaakt indien nodig. |

### Voorbeelddatabase gebruiken

Plaats de meegeleverde voorbeelddatabase op de locatie die in `path` staat
(standaard `gym.db` in de hoofdmap), of zet `path` naar de plaats waar je ze
hebt bewaard.

Geen voorbeelddatabase? Laat dan voorbeeldgegevens aanmaken met:

```
python seed_voorbeeld.py
```

## Opstarten

```
python main.py
```

Je krijgt een menu waarin je een nummer kiest. Rapporten worden bewaard als
`trainingen_<datum>.csv` in de rapportmap, met `;` als scheidingsteken zodat
Excel het direct correct opent.