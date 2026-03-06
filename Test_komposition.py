from dataclasses import dataclass
from typing import List


# Klasse Modul
@dataclass
class Modul:
    name: str                                           #Name des Moduls
    ects: int                                           #ECTS Punkte

# Klasse Semester enthält mehrere Module
@dataclass
class Semester:
    nummer: int                                         #Semesternummer
    module: List[Modul]                                 #Module als Liste



# Module erstellen
modul1 = Modul("Programmierung mit Python", 5)
modul2 = Modul("Einführung in den Datenschutz", 5)
modul3 = Modul("Einführung in die IT-Sicherheit", 5)

# Semester erstellen und Module hinzufügen
semester1 = Semester(1, [modul1, modul2, modul3])

# Ausgabe
print("Semester:", semester1.nummer)
print("Module im Semester:")
for modul in semester1.module:
    print("-", modul.name, "| ECTS:", modul.ects)