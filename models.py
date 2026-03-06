# models.py
from __future__ import annotations
from dataclasses import dataclass
from datetime import date
from enum import Enum
from typing import Optional


#Klasse Modulstatus als Enum
class ModulStatus(str, Enum):
    OFFEN = "offen"
    IN_BEARBEITUNG = "in_bearbeitung"
    ABGESCHLOSSEN = "abgeschlossen"

#Klasse Modul Fortschritt mit Start- und Enddatum
@dataclass
class ModulFortschritt:
    startdatum: Optional[date] = None
    abschlussdatum: Optional[date] = None

#Klasse Modul mit Name, ECTS, Status, Note und fortschritt
@dataclass
class Modul:
    name: str
    ects: int
    status: ModulStatus = ModulStatus.OFFEN
    note: Optional[float] = None
    fortschritt: Optional[ModulFortschritt] = None