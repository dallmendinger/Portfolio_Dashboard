from repository import StudiumRepository
from models import Modul, ModulStatus

repo = StudiumRepository()

repo.speichere_modul(Modul("Mathe", 5, ModulStatus.ABGESCHLOSSEN, 2.0))
repo.speichere_modul(Modul("Programmierung", 5, ModulStatus.OFFEN, None))

for m in repo.lade_module():
    print(m)