from datetime import datetime
import json
from abc import ABC, abstractmethod

class Horodatable:
    def horodatage(self):
        return f"[LOG] Action à {datetime.now()}"

class Validable(ABC):
    @abstractmethod
    def valider(self):
        pass

class Serializable:
    def to_json(self):
        return json.dumps(self.__dict__, ensure_ascii=False)

class Historisable:
    def __init__(self):
        self._historique = []

    def enregistrer_action(self, action):
        timestamp = datetime.now().isoformat()
        self._historique.append({"action " : action, "timestamp": timestamp})

    def historique(self):
        return list(self._historique)

class Document(Historisable, Horodatable, Serializable, Validable):
    def __init__(self, titre, contenu):
        super().__init__()
        self.titre = titre
        self.contenu = contenu

    def valider(self):
        if not self.titre:
            raise ValueError("Titre manquant")

    def sauvegarder(self):
        log = self.horodatage()
        self.enregistrer_action("sauvegarde")
        self.valider()
        print(log)
        print("Validation OK")
        print(f"Document '{self.titre}' sauvegarde.")

doc = Document("Rapport", "Contenu important")
doc.sauvegarder()
print(doc.to_json())
print(doc.historique())