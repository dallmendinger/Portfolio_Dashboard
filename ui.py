# Enthält die grafische Benutzeroberfläche des Dashboards mit tkinter.
# Die UI zeigt Kennzahlen und Module an und ermöglicht
# das Hinzufügen, Bearbeiten und Löschen von Modulen.

import tkinter as tk
from tkinter import font
from datetime import datetime
from collections import defaultdict
from models import Modul, ModulStatus, ModulFortschritt


class DashboardUI:
    """Stellt die grafische Benutzeroberfläche des Dashboard-Prototyps bereit."""
    # TZ-I-Semesterzuordnung ohne Wahlpflichtfächer und Bachelorarbeit
    SEMESTER_MAPPING = {
        # Semester 1
        "Betriebssysteme, Rechnernetze und verteilte Systeme": 1,
        "Einführung in Datenschutz und IT-Sicherheit": 1,
        "Einführung in die Programmierung mit Python": 1,
        "Einführung in das wissenschaftliche Arbeiten für IT und Technik": 1,
        "Projekt: Objektorientierte und funktionale Programmierung mit Python": 1,
        # Semester 2
        "Einführung in die Netzwerkforensik": 2,
        "Mathematik Grundlagen I": 2,
        "Statistik - Wahrscheinlichkeit und deskriptive Statistik": 2,
        # Semester 3
        "Requirements Engineering": 3,
        "Projekt: Agiles Projektmanagement": 3,
        "Grundzüge des System-Pentestings": 3,
        "Theoretische Informatik und Mathematische Logik": 3,
        # Semester 4
        "Social Engineering und Insider Threats": 4,
        "Technische und betriebliche IT-Sicherheitskonzeptionen": 4,
        "Projekt: Social Engineering": 4,
        # Semester 5
        "DevSecOps und gängige Software-Schwachstellen": 5,
        "Kryptografische Verfahren": 5,
        "Host- und Softwareforensik": 5,
        "Seminar: Aktuelle Themen in Computer Science": 5,
        "Projekt: Einsatz und Konfiguration von SIEM-Systemen": 5,
        # Semester 6
        "Threat Modeling": 6,
        "Standards der Informationssicherheit": 6,
        # Semester 7
        "Projekt: Allgemeine Programmierung mit C/C++": 7,
    }

    def __init__(self, controller):
        """Initialisiert die Benutzeroberfläche und erstellt alle UI-Bereiche."""
        self.controller = controller
        self.root = tk.Tk()
        self.root.title("Dashboard")
        self.root.geometry("1200x1000")
        self.root.minsize(1000, 850)
        self.big_font = font.Font(size=24, weight="bold")
        self.small_font = font.Font(size=18)

        # Ordnet jeder Zeile der Listbox entweder ein Modul oder None zu.
        # Dadurch können auch Semesterüberschriften angezeigt werden,
        # ohne dass die Modulauswahl verrutscht.
        self.listbox_mapping = []
        self._erstelle_kacheln()
        self._erstelle_modulliste()
        self._erstelle_tracker()
        self._erstelle_eingabe()
        self._erstelle_bearbeiten()


    # UI-Aufbau
    def _erstelle_kacheln(self):
        """Erstellt die Kennzahlen-Kacheln für Dashboard, Leistungsübersicht und Zeitplan."""
        daten = self.controller.lade_dashboard_daten()
        self.module_liste = daten["module"]
        abgeschlossen, soll_48, soll_42 = self.controller.lade_zeitplan()

        ist_prozent = abgeschlossen / len(self.module_liste)
        soll_48_prozent = soll_48 / len(self.module_liste)
        soll_42_prozent = soll_42 / len(self.module_liste)

        # Der Zeitplan wird auf Basis der Gesamtanzahl der Module
        # sowie der geplanten Studiendauer von 48 bzw. 42 Monaten berechnet.
        zeitplan_text = (
            f"Ist: {ist_prozent:.0%}\n"
            f"Soll 48M: {soll_48_prozent:.0%}\n"
            f"Soll 42M: {soll_42_prozent:.0%}"
        )

        durchschnitt = daten["durchschnitt"]
        durchschnitt_text = "Keine Note" if durchschnitt is None else f"{durchschnitt:.2f}"

        kachel_frame = tk.Frame(self.root)
        kachel_frame.pack(pady=20)

        kacheln = [
            ("Abgeschlossene Module", str(daten["abgeschlossene"]), self.big_font),
            ("Erreichte ECTS",        str(daten["ects"]),           self.big_font),
            ("Durchschnittsnote",     durchschnitt_text,            self.big_font),
            ("Zeitplan",              zeitplan_text,                self.big_font),
        ]

        for col, (titel, wert, f) in enumerate(kacheln):
            frame = tk.LabelFrame(kachel_frame, text=titel, padx=20, pady=20)
            frame.grid(row=0, column=col, padx=10)
            tk.Label(frame, text=wert, width=12, height=3, font=f, justify="center").pack()

    def _erstelle_modulliste(self):
        """Erstellt die semesterweise gruppierte Modulliste mit Auswahlfunktion."""
        listen_frame = tk.LabelFrame(self.root, text="Module", padx=10, pady=10)
        listen_frame.pack(fill="both", expand=True, padx=20, pady=20)

        self.listbox = tk.Listbox(listen_frame)
        self.listbox.pack(fill="both", expand=True)
        self.listbox.bind("<<ListboxSelect>>", self.zeige_modul_tracker)

        semester_dict = defaultdict(list)
        for modul in self.module_liste:
            semester = self.SEMESTER_MAPPING.get(modul.name, 0)
            semester_dict[semester].append(modul)

        for semester in sorted(semester_dict.keys()):
            titel = "--- Nicht zugeordnet ---" if semester == 0 else f"--- Semester {semester} ---"
            self.listbox.insert(tk.END, titel)
            self.listbox_mapping.append(None)

            for modul in semester_dict[semester]:
                text = f"{modul.name} | {modul.ects} ECTS | {modul.status.value}"
                if modul.fortschritt is not None and modul.fortschritt.note is not None:
                    text += f" | Note: {modul.fortschritt.note:.1f}"
                self.listbox.insert(tk.END, text)
                self.listbox_mapping.append(modul)

    def _erstelle_tracker(self):
        """Erstellt den Bereich zur Anzeige des Fortschritts eines ausgewählten Moduls."""
        tracker_frame = tk.LabelFrame(self.root, text="Modul-Tracker", padx=10, pady=10)
        tracker_frame.pack(fill="x", padx=20, pady=10)

        self.tracker_label = tk.Label(
            tracker_frame,
            text="Kein Modul ausgewählt",
            anchor="w",
            justify="left",
        )
        self.tracker_label.pack(fill="x")

    def _erstelle_eingabe(self):
        """Erstellt den Eingabebereich zum Hinzufügen neuer Module."""
        eingabe_frame = tk.LabelFrame(self.root, text="Neues Modul hinzufügen", padx=10, pady=10)
        eingabe_frame.pack(fill="x", padx=20, pady=10)

        tk.Label(eingabe_frame, text="Name:").grid(row=0, column=0)
        self.name_entry = tk.Entry(eingabe_frame)
        self.name_entry.grid(row=0, column=1)

        tk.Label(eingabe_frame, text="ECTS:").grid(row=1, column=0)
        self.ects_entry = tk.Entry(eingabe_frame)
        self.ects_entry.grid(row=1, column=1)

        tk.Button(
            eingabe_frame,
            text="Modul hinzufügen",
            command=self.modul_hinzufuegen,
        ).grid(row=2, column=0, columnspan=2, pady=10)

    def _erstelle_bearbeiten(self):
        """Erstellt den Bereich zum Bearbeiten oder Löschen eines ausgewählten Moduls."""
        bearbeiten_frame = tk.LabelFrame(
            self.root, text="Ausgewähltes Modul bearbeiten", padx=10, pady=10
        )
        bearbeiten_frame.pack(fill="x", padx=20, pady=10)

        tk.Label(bearbeiten_frame, text="Status:").grid(row=0, column=0)
        self.status_var = tk.StringVar(value="offen")
        tk.OptionMenu(
            bearbeiten_frame, self.status_var, "offen", "in_bearbeitung", "abgeschlossen"
        ).grid(row=0, column=1)

        tk.Label(bearbeiten_frame, text="Note:").grid(row=1, column=0)
        self.note_entry = tk.Entry(bearbeiten_frame)
        self.note_entry.grid(row=1, column=1)

        tk.Label(bearbeiten_frame, text="Startdatum (TT-MM-JJJJ):").grid(row=2, column=0)
        self.startdatum_entry = tk.Entry(bearbeiten_frame)
        self.startdatum_entry.grid(row=2, column=1)

        tk.Button(
            bearbeiten_frame,
            text="Änderungen speichern",
            command=self.modul_bearbeiten,
        ).grid(row=3, column=0, columnspan=2, pady=10)

        tk.Button(
            bearbeiten_frame,
            text="Modul löschen",
            command=self.modul_loeschen,
        ).grid(row=4, column=0, columnspan=2, pady=5)


    # Hilfsmethoden
    def _aktualisiere_ui(self):
        """Aktualisiert die Benutzeroberfläche durch erneutes Erstellen des Fensters."""
        self.root.destroy()
        DashboardUI(self.controller).run()

    def get_ausgewaehltes_modul(self) -> Modul | None:
        """Gibt das aktuell in der Listbox ausgewählte Modul zurück."""
        index = self.listbox.curselection()
        if not index:
            return None
        return self.listbox_mapping[index[0]]


    # Aktionen

    def modul_hinzufuegen(self):
        """Liest die Eingabe aus und fügt ein neues Modul hinzu."""
        name = self.name_entry.get().strip()
        ects_text = self.ects_entry.get().strip()

        if not name or not ects_text:
            print("Name oder ECTS fehlt")
            return

        try:
            ects = int(ects_text)
        except ValueError:
            print("ECTS ist keine Zahl")
            return

        self.controller.modul_hinzufuegen(Modul(name=name, ects=ects, status=ModulStatus.OFFEN))
        self._aktualisiere_ui()

    def modul_bearbeiten(self):
        """Aktualisiert Status, Note und Startdatum des ausgewählten Moduls."""
        modul = self.get_ausgewaehltes_modul()
        if modul is None:
            print("Kein gültiges Modul ausgewählt")
            return

        modul.status = ModulStatus(self.status_var.get())

        if modul.fortschritt is None:
            modul.fortschritt = ModulFortschritt()

        note_text = self.note_entry.get().strip()
        if note_text:
            try:
                modul.fortschritt.note = float(note_text)
            except ValueError:
                print("Ungültige Note")
                return
        else:
            modul.fortschritt.note = None

        startdatum_text = self.startdatum_entry.get().strip()
        if startdatum_text:
            try:
                modul.fortschritt.startdatum = datetime.strptime(startdatum_text, "%d-%m-%Y").date()
            except ValueError:
                print("Ungültiges Datum (Format TT-MM-JJJJ)")
                return
        else:
            modul.fortschritt.startdatum = None

        self.controller.modul_aktualisieren(modul)
        self._aktualisiere_ui()

    def modul_loeschen(self):
        """Löscht das aktuell ausgewählte Modul."""
        modul = self.get_ausgewaehltes_modul()
        if modul is None:
            print("Kein gültiges Modul ausgewählt")
            return

        self.controller.modul_loeschen(modul)
        self._aktualisiere_ui()

    def zeige_modul_tracker(self, _event=None):
        """Zeigt Startdatum und vergangene Tage des ausgewählten Moduls im Tracker an."""
        modul = self.get_ausgewaehltes_modul()
        if modul is None:
            self.tracker_label.config(text="Kein Modul ausgewählt")
            return

        startdatum_text = "nicht gesetzt"
        tage_text = "nicht berechenbar"

        if modul.fortschritt is not None and modul.fortschritt.startdatum is not None:
            startdatum_text = modul.fortschritt.startdatum.strftime("%d-%m-%Y")
            tage = self.controller.berechne_tage_seit_start(modul)
            if tage is not None:
                tage_text = str(tage)

        self.tracker_label.config(text=(
            f"Modul: {modul.name}\n"
            f"Startdatum: {startdatum_text}\n"
            f"Tage seit Start: {tage_text}"
        ))

    def run(self):
        """Startet die grafische Benutzeroberfläche."""
        self.root.mainloop()
