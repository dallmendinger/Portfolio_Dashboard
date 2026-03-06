import sqlite3
from models import Modul, ModulStatus


class StudiumRepository:
    def __init__(self, db_name: str = "studium.db"):
        self.db_name = db_name
        self.create_tables()

    def create_tables(self):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS modul (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            ects INTEGER NOT NULL,
            status TEXT NOT NULL,
            note REAL
        )
        """)

        conn.commit()
        conn.close()

    def speichere_modul(self, modul: Modul):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO modul (name, ects, status, note) VALUES (?, ?, ?, ?)",
            (modul.name, modul.ects, modul.status.value, modul.note)
        )

        conn.commit()
        conn.close()

    def lade_module(self) -> list[Modul]:
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()

        cursor.execute("SELECT name, ects, status, note FROM modul")
        rows = cursor.fetchall()

        conn.close()

        module: list[Modul] = []
        for name, ects, status, note in rows:
            module.append(
                Modul(
                    name=name,
                    ects=ects,
                    status=ModulStatus(status),
                    note=note
                )
            )
        return module
    