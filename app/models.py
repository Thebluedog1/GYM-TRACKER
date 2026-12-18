class Oefening:
    """Een oefening, bv. Bench press (spiergroep: borst)."""

    def __init__(self, id, naam, spiergroep):
        self.id = id
        self.naam = naam
        self.spiergroep = spiergroep

    def __str__(self):
        return f"[{self.id}] {self.naam} ({self.spiergroep})"
    

class Training:
    """Een uitgevoerde set van een oefening op een bepaalde dag."""

    def __init__(self, id, oefening_id, oefening_naam, datum, sets, herhalingen, gewicht_kg):
        self.id = id
        self.oefening_id = oefening_id
        self.oefening_naam = oefening_naam
        self.datum = datum
        self.sets = sets
        self.herhalingen = herhalingen
        self.gewicht_kg = gewicht_kg

    @property
    def volume(self):
        """Totaal getild gewicht: sets x herhalingen x gewicht."""
        return self.sets * self.herhalingen * self.gewicht_kg
    
    def __str__(self):
        return (
            f"[{self.id}] {self.datum} - {self.oefening_naam}: "
            f"{self.sets}x{self.herhalingen} @ {self.gewicht_kg:g} kg"
        )