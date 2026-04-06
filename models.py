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
    """Studiengang mit Gesamt-ECTS und zugehörigen Semestern."""
    name: str
    ects_gesamt: int
    semester: List["Semester"]

# Klasse Semester
@dataclass
class Semester:
    """Semester enthält die zugehörigen Module."""
    nummer: int
    module: List["Modul"]

# Klasse Modul
@dataclass
class Modul:
    """Modul mit ECTS, Status und Fortschritt."""
    name: str
    ects: int
    status: "ModulStatus" = None
    fortschritt: Optional["ModulFortschritt"] = None

    @property
    def ist_abgeschlossen(self) -> bool:
        """Gibt zurück, ob das Modul abgeschlossen ist."""
        return self.status == ModulStatus.ABGESCHLOSSEN

# Klasse Modulstatus als Enum
class ModulStatus(str, Enum):
    """Definiert die möglichen Status eines Moduls."""
    OFFEN = "offen"
    IN_BEARBEITUNG = "in_bearbeitung"
    ABGESCHLOSSEN = "abgeschlossen"

# Klasse Modul Fortschritt
@dataclass
class ModulFortschritt:
    """Speichert Fortschrittsdaten eines Moduls wie Startdatum und Note."""
    startdatum: Optional[date] = None
    abschlussdatum: Optional[date] = None
    note: Optional[float] = None

    def hat_note(self) -> bool:
        return self.note is not None

Modul.status = ModulStatus.OFFEN