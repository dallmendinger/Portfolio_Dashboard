# Startpunkt des Programms.
# Hier werden Repository, Service, Controller und UI erzeugt
# und anschließend das Dashboard gestartet.

from repository import StudiumRepository
from service import DashboardService
from controller import DashboardController
from ui import DashboardUI


def main():
    """Startet das Dashboard, initialisiert Controller, Service und Repository und öffnet die Benutzeroberfläche."""
    repository = StudiumRepository()
    service = DashboardService()
    controller = DashboardController(repository, service)

    daten = controller.lade_dashboard_daten()
    print(daten)

    ui = DashboardUI(controller)
    ui.run()


if __name__ == "__main__":
    main()

