# Enthält die Datenbankschicht des Dashboards.
# Das Repository übernimmt das Laden, Speichern, Aktualisieren
# und Löschen von Modulen in der SQLite-Datenbank.

import sqlite3
from models import Modul, ModulStatus, ModulFortschritt

#Klasse Repository
class StudiumRepository:
    def __init__(self, db_name: str = "studium.db"):
        """Initialisiert das Repository und erstellt bei Bedarf die Datenbanktabellen."""
        self.db_name = db_name
        self.create_tables()

    def create_tables(self):
        """Erstellt die benötigte Modultabelle in der SQLite-Datenbank."""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS modul (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            ects INTEGER NOT NULL,
            status TEXT NOT NULL,
            note REAL,
            startdatum TEXT
        )
        """)
        try:
            cursor.execute("ALTER TABLE modul ADD COLUMN startdatum TEXT")
        except sqlite3.OperationalError:
            pass

        conn.commit()
        conn.close()

    #Speichert manuell angelegte Module in die SQLite-Datenbank
    def speichere_modul(self, modul: Modul):
        """Speichert ein neues Modul mit optionaler Note und Startdatum in der Datenbank."""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()

        note = None
        startdatum = None

        if modul.fortschritt is not None:
            note = modul.fortschritt.note
            if modul.fortschritt.startdatum is not None:
                startdatum = modul.fortschritt.startdatum.isoformat()

        cursor.execute(
            "INSERT INTO modul (name, ects, status, note, startdatum) VALUES (?, ?, ?, ?, ?)",
            (modul.name, modul.ects, modul.status.value, note, startdatum)
        )

        conn.commit()
        conn.close()
    #Lädt die Module aus der SQLite-Datenbank
    def lade_module(self) -> list[Modul]:
        """Lädt alle Module aus der SQLite-Datenbank und gibt sie als Objektliste zurück."""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()

        cursor.execute("SELECT name, ects, status, note, startdatum FROM modul")
        rows = cursor.fetchall()

        conn.close()

        module: list[Modul] = []
        for name, ects, status, note, startdatum in rows:
            fortschritt = None
            if note is not None or startdatum is not None:
                fortschritt = ModulFortschritt(note=note)

                if startdatum is not None:
                    from datetime import datetime
                    fortschritt.startdatum = datetime.strptime(startdatum, "%Y-%m-%d").date()

            module.append(
                Modul(
                    name=name,
                    ects=ects,
                    status=ModulStatus(status),
                    fortschritt=fortschritt
                )
            )
        return module
    # Update des Moduls
    def update_modul(self, modul: Modul):
        """Aktualisiert Status, Note und Startdatum eines bestehenden Moduls."""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()

        note = None
        startdatum = None
        if modul.fortschritt is not None:
            note = modul.fortschritt.note
            if modul.fortschritt.startdatum is not None:
                startdatum = modul.fortschritt.startdatum.isoformat()

        cursor.execute(
            "UPDATE modul SET status = ?, note = ?, startdatum = ? WHERE name = ?",
            (modul.status.value, note, startdatum, modul.name)
        )

        conn.commit()
        conn.close()
    # Modul löschen
    def delete_modul(self, modul: Modul):
        """Löscht ein Modul anhand seines Namens aus der Datenbank."""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM modul WHERE name = ?",
            (modul.name,)
        )

        conn.commit()
        conn.close()
