import sqlite3

DB_FILE = "studium.db"

def main() -> None:
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()

    # Tabelle für Kurse/Module (falls noch nicht vorhanden)
    cur.execute("""
    CREATE TABLE IF NOT EXISTS kurs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        ects INTEGER NOT NULL,
        status TEXT NOT NULL,
        note REAL
    )
    """)

    # Optional: Testdaten "sauber" neu setzen (damit du beim wiederholten Run keine Duplikate bekommst)
    cur.execute("DELETE FROM kurs")

    # 2 Kurse einfügen
    kurse = [
        ("Einführung in Datenschutz und IT-Sicherheit", 5, "abgeschlossen", 2.3),
        ("Einführung in die Programmierung mit Python", 5, "offen", None),
    ]
    cur.executemany(
        "INSERT INTO kurs (name, ects, status, note) VALUES (?, ?, ?, ?)",
        kurse
    )

    conn.commit()

    # Kurse wieder auslesen und auf Konsole ausgeben
    cur.execute("SELECT id, name, ects, status, note FROM kurs ORDER BY id")
    rows = cur.fetchall()

    print("Kurse in der Datenbank:")
    for kurs_id, name, ects, status, note in rows:
        note_text = "-" if note is None else f"{note:.1f}"
        print(f"{kurs_id}: {name} | {ects} ECTS | {status} | Note: {note_text}")

    conn.close()

if __name__ == "__main__":
    main()