# Enthält die fachliche Logik des Dashboards.
# Hier werden Kennzahlen wie Durchschnittsnote, ECTS,
# Zeitplan und Tage seit dem Modulstart berechnet.

from datetime import date
from models import Modul

# Klasse DashboardService
class DashboardService:

    # Berechnung der Durchschnittsnote
    def berechne_durchschnittsnote(self, module: list[Modul]) -> float | None:
        """Berechnet die Durchschnittsnote aller abgeschlossenen Module."""
        noten = []

        for modul in module:
            if modul.ist_abgeschlossen and modul.fortschritt is not None and modul.fortschritt.hat_note():
                noten.append(modul.fortschritt.note)

        if not noten:
            return None

        return sum(noten) / len(noten)

    # Berechnung der erreichten ECTS
    def berechne_ects(self, module: list[Modul]) -> int:
        """Berechnet die Summe der ECTS aller abgeschlossenen Module."""
        ects_summe = 0

        for modul in module:
            if modul.ist_abgeschlossen:
                ects_summe += modul.ects

        return ects_summe

    # Berechnung der abgeschlossenen Module
    def berechne_abgeschlossene_module(self, module: list[Modul]) -> int:
        """Zählt die Anzahl der abgeschlossenen Module."""
        anzahl = 0

        for modul in module:
            if modul.ist_abgeschlossen:
                anzahl += 1

        return anzahl

    # Berechnung der vergangenen Tage seit Start des Moduls
    def berechne_tage_seit_start(self, modul: Modul) -> int | None:
        """Berechnet die Anzahl der Tage seit dem Startdatum eines Moduls."""
        if modul.fortschritt is None or modul.fortschritt.startdatum is None:
            return None

        return (date.today() - modul.fortschritt.startdatum).days

    # Berechnung des gesamten Fortschritts anhand der ETCS der abgeschlossenen zu den Gesamtmodulen
    def berechne_zeitplan_fortschritt(self, module):
        """Berechnet den IST- und SOLL-Fortschritt basierend auf ECTS und Studiendauer."""
        gesamt_ects = len(module) * 5

        # erreichte ECTS
        erreichte_ects = sum(m.ects for m in module if m.status.value == "abgeschlossen")

        # IST-Fortschritt
        ist = erreichte_ects / gesamt_ects if gesamt_ects > 0 else 0

        # SOLL-Fortschritt
        start = date(2025, 10, 1)
        heute = date.today()
        vergangene_tage = (heute - start).days

        #Gesamt Tage von 4 * 365 Tagen
        gesamt_tage = 1460
        soll = vergangene_tage / gesamt_tage

        return ist, soll

    # Berechnung des zeitlichen Fortschrittes anhand von erreichten ECTS zu der jetzigen Zeit
    def berechne_zeitplan(self, module, startdatum):
        """Vergleicht den tatsächlichen Fortschritt mit dem Soll-Fortschritt für 48 und 42 Monate."""
        gesamt_module = len(module)
        abgeschlossen = len([m for m in module if m.status.value == "abgeschlossen"])

        heute = date.today()

        # Monate berechnen
        monate = (heute.year - startdatum.year) * 12 + (heute.month - startdatum.month)

        # Soll
        soll_48 = (monate / 48) * gesamt_module
        soll_42 = (monate / 42) * gesamt_module

        return abgeschlossen, soll_48, soll_42