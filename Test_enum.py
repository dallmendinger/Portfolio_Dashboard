from enum import Enum
from dataclasses import dataclass


# Enum für Modulstatus
class ModulStatus(Enum):
    OFFEN = "offen"                         #Modulstatus Offen
    IN_BEARBEITUNG = "in Bearbeitung"       #Modulstatus in bearbeitung
    ABGESCHLOSSEN = "abgeschlossen"         #Modulstatus abgeschlossen


# Klasse Modul
@dataclass
class Modul:
    name: str                               #Name des Moduls
    status: ModulStatus                     #Status des Moduls


# Testdaten mit Modulname und dem Modulstatus
modul1 = Modul("Programmierung mit Python", ModulStatus.ABGESCHLOSSEN)
modul2 = Modul("Einführung in den Datenschutz", ModulStatus.IN_BEARBEITUNG)
modul3 = Modul("Einführung in die IT-Sicherheit", ModulStatus.OFFEN)


# Ausgabe
print("Modul:", modul1.name, "| Status:", modul1.status.value)
print("Modul:", modul2.name, "| Status:", modul2.status.value)
print("Modul:", modul3.name, "| Status:", modul3.status.value)