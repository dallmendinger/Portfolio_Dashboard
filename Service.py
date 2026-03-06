from datetime import date
from models import Modul, ModulStatus


class DashboardService:

    def berechne_durchschnittsnote(self, module: list[Modul]) -> float | None:
        noten = []

        for modul in module:
            if modul.status == ModulStatus.ABGESCHLOSSEN and modul.note is not None:
                noten.append(modul.note)

        if not noten:
            return None

        return sum(noten) / len(noten)

    def berechne_ects(self, module: list[Modul]) -> int:
        ects_summe = 0

        for modul in module:
            if modul.status == ModulStatus.ABGESCHLOSSEN:
                ects_summe += modul.ects

        return ects_summe

    def berechne_abgeschlossene_module(self, module: list[Modul]) -> int:
        anzahl = 0

        for modul in module:
            if modul.status == ModulStatus.ABGESCHLOSSEN:
                anzahl += 1

        return anzahl

    def berechne_tage_seit_start(self, modul: Modul) -> int | None:
        if modul.fortschritt is None or modul.fortschritt.startdatum is None:
            return None

        return (date.today() - modul.fortschritt.startdatum).days