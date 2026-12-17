import configparser
import sys
from pathlib import Path

CONFIG_BESTAND = Path(__file__).resolve().parent.parent / "config.ini"


def laad_config() -> configparser.ConfigParser:
    """Leest config.ini in. Stopt met een duidelijke melding als het ontbreekt."""
    if not CONFIG_BESTAND.exists():
        print("config.ini niet gevonden.")
        print("Kopieer config.example.ini naar config.ini en pas het aan.")
        sys.exit(1)

    config = configparser.ConfigParser()
    config.read(CONFIG_BESTAND)
    return config