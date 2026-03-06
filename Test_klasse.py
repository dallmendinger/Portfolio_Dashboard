from dataclasses import dataclass
from typing import Optional

#Klasse Modul
@dataclass
class Modul:                        # Klasse Modul
    name: str                       # Name des Moduls
    ects: int                       # ECTS Punkte des Moduls
    note: Optional[float] = None    # Note (optional falls noch nicht abgeschlossen)

#Testdaten für Modul inklusive ECTS und Note
modul1 = Modul(name= "Programmierung mit Python",ects= 5,note= 2.3)
modul2 = Modul(name= "Einführung in den Datenschutz", ects= 5, note= 1.7)

#Ausgabe
print("Modulname:",modul1.name)
print("ECTS:",modul1.ects)
print("Note:",modul1.note)

print()

print("Modulname:", modul2.name)
print("ECTS:", modul2.ects)
print("Note:", modul2.note)