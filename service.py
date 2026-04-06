# Enthält die fachliche Logik des Dashboards.
# Hier werden Kennzahlen wie Durchschnittsnote, ECTS,
# Zeitplan und Tage seit dem Modulstart berechnet.

from datetime import date
from models import Modul


class DashboardService:

    def berechne_durchschnittsnote(self, module: list[Modul]) -> float | None:
        """Berechnet die Durchschnittsnote aller abgeschlossenen Module."""
        noten = []

        for modul in module:
            if modul.ist_abgeschlossen and modul.fortschritt is not None and modul.fortschritt.hat_note():
                noten.append(modul.fortschritt.note)

        if not noten:
            return None

        return sum(noten) / len(noten)

    def berechne_ects(self, module: list[Modul]) -> int:
        ects_summe = 0

        for modul in module:
            if modul.ist_abgeschlossen:
                ects_summe += modul.ects

        return ects_summe

    def berechne_abgeschlossene_module(self, module: list[Modul]) -> int:
        anzahl = 0

        for modul in module:
            if modul.ist_abgeschlossen:
                anzahl += 1

        return anzahl

    def berechne_tage_seit_start(self, modul: Modul) -> int | None:
        if modul.fortschritt is None or modul.fortschritt.startdatum is None:
            return None

        return (date.today() - modul.fortschritt.startdatum).days

    def berechne_zeitplan_fortschritt(self, module):
        gesamt_ects = len(module) * 5

        # erreichte ECTS
        erreichte_ects = sum(m.ects for m in module if m.status.value == "abgeschlossen")

        # IST-Fortschritt
        ist = erreichte_ects / gesamt_ects if gesamt_ects > 0 else 0

        # SOLL-Fortschritt (vereinfacht: 3 Jahre = 1095 Tage)
        start = date(2024, 1, 1)  # kannst du später schöner machen
        heute = date.today()
        vergangene_tage = (heute - start).days

        gesamt_tage = 1095
        soll = vergangene_tage / gesamt_tage

        return ist, soll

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