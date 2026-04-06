# Enthält die Domänenklassen des Dashboards:
# Modul, ModulFortschritt und ModulStatus.
# Diese Klassen bilden die fachlichen Datenstrukturen des Systems ab.

from __future__ import annotations
from dataclasses import dataclass
from datetime import date
from enum import Enum
from typing import Optional, List


# Klasse Studiengang
@dataclass
class Studiengang:
    name: str
    ects_gesamt: int
    semester: List["Semester"]


# Klasse Semester
@dataclass
class Semester:
    nummer: int
    module: List["Modul"]


# Klasse Modul
@dataclass
class Modul:
    name: str
    ects: int
    status: "ModulStatus" = None  # Default unten setzen
    fortschritt: Optional["ModulFortschritt"] = None

    @property
    def ist_abgeschlossen(self) -> bool:
        return self.status == ModulStatus.ABGESCHLOSSEN


# Klasse Modulstatus als Enum
class ModulStatus(str, Enum):
    OFFEN = "offen"
    IN_BEARBEITUNG = "in_bearbeitung"
    ABGESCHLOSSEN = "abgeschlossen"


# Klasse Modul Fortschritt
@dataclass
class ModulFortschritt:
    startdatum: Optional[date] = None
    abschlussdatum: Optional[date] = None
    note: Optional[float] = None

    def hat_note(self) -> bool:
        return self.note is not None


# 👉 Default nachträglich setzen (wichtig!)
Modul.status = ModulStatus.OFFEN