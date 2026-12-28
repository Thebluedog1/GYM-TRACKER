from app.config import laad_config
from app.database import maak_tabellen, maak_verbinding
from app.menu import start_menu


def main():
    config = laad_config()
    verbinding = maak_verbinding(config["database"]["path"])
    maak_tabellen(verbinding)
    try:
        start_menu(verbinding, config["rapport"]["output_folder"])
    finally:
        verbinding.close()


if __name__ == "__main__":
    main()