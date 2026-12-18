class Oefening:
    """Een oefening, bv. Bench press (spiergroep: borst)."""

    def __init__(self, id, naam, spiergroep):
        self.id = id
        self.naam = naam
        self.spiergroep = spiergroep

    def __str__(self):
        return f"[{self.id}] {self.naam} ({self.spiergroep})"