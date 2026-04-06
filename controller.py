# Der Controller vermittelt zwischen Benutzeroberfläche,
# Service und Repository.
# Er koordiniert die Aktionen des Dashboards.

from repository import StudiumRepository
from service import DashboardService
from datetime import date


class DashboardController:
    def __init__(self, repository: StudiumRepository, service: DashboardService):
        self.repository = repository
        self.service = service

    def lade_dashboard_daten(self):
        """Lädt alle Moduldaten und bereitet sie für die Anzeige im Dashboard vor."""
        module = self.repository.lade_module()

        durchschnitt = self.service.berechne_durchschnittsnote(module)
        ects = self.service.berechne_ects(module)
        abgeschlossene = self.service.berechne_abgeschlossene_module(module)

        return {
            "module": module,
            "durchschnitt": durchschnitt,
            "ects": ects,
            "abgeschlossene": abgeschlossene
        }

    def modul_hinzufuegen(self, modul):
        self.repository.speichere_modul(modul)

    def modul_aktualisieren(self, modul):
        self.repository.update_modul(modul)

    def modul_loeschen(self, modul):
        self.repository.delete_modul(modul)

    def berechne_tage_seit_start(self, modul):
        return self.service.berechne_tage_seit_start(modul)

    def lade_zeitplan(self):
        module = self.repository.lade_module()
        startdatum = date(2025, 10, 1)  # hier dein Studienstart
        return self.service.berechne_zeitplan(module, startdatum)

    def berechne_zeitplan(self, module):
        gesamt_module = len(module)
        abgeschlossen = len([m for m in module if m.status.value == "abgeschlossen"])

        startdatum = date(2024, 1, 1)  # 👉 dein Studienstart
        heute = date.today()

        monate = (heute.year - startdatum.year) * 12 + (heute.month - startdatum.month)

        soll_48 = (monate / 48) * gesamt_module
        soll_42 = (monate / 42) * gesamt_module

        return abgeschlossen, soll_48, soll_42
