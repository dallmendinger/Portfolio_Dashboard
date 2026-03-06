from datetime import date
from models import Modul, ModulStatus, ModulFortschritt
from Service import DashboardService

# Testdaten
modul1 = Modul(
    name="Programmierung mit Python",
    ects=5,
    status=ModulStatus.ABGESCHLOSSEN,
    note=2.3
)

modul2 = Modul(
    name="Einführung in den Datenschutz",
    ects=5,
    status=ModulStatus.ABGESCHLOSSEN,
    note=1.7
)

modul3 = Modul(
    name="IT-Sicherheit",
    ects=5,
    status=ModulStatus.IN_BEARBEITUNG,
    note=None,
    fortschritt=ModulFortschritt(startdatum=date(2025, 9, 1))
)

module = [modul1, modul2, modul3]

# Service erzeugen
service = DashboardService()

# Berechnungen
durchschnitt = service.berechne_durchschnittsnote(module)
ects = service.berechne_ects(module)
abgeschlossene = service.berechne_abgeschlossene_module(module)
tage = service.berechne_tage_seit_start(modul3)

# Ausgabe
print("Durchschnittsnote:", durchschnitt)
print("Erreichte ECTS:", ects)
print("Abgeschlossene Module:", abgeschlossene)
print("Tage seit Start von modul3:", tage)