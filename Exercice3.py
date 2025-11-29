from datetime import datetime
import copy


class ValidationMixin:
    def valider_titre(self):
        if not hasattr(self, "titre") or not self.titre.strip():
            raise ValueError("Le titre de la tache ne peut pas etre vide.")


class HistoriqueMixin:
    def __init__(self):
        self._historique = []

    def enregistrer_etat(self, ancienne_description):
        sauvegarde = {
            "timestamp": datetime.now(),
            "ancienne_description": ancienne_description
        }
        self._historique.append(copy.deepcopy(sauvegarde))


class JournalisationMixin:
    def journaliser(self, message):
        print(f"[Journal] {datetime.now()} : {message}")



class Tache(ValidationMixin, HistoriqueMixin, JournalisationMixin):
    def __init__(self, titre, description):
        HistoriqueMixin.__init__(self)   

        self.titre = titre
        self.description = description
        self.date_creation = datetime.now()

        self.valider_titre()
        self.journaliser(f"Tache creee : {self.titre}")

    def mettre_a_jour(self, nouvelle_description):
        self.valider_titre()

        self.enregistrer_etat(self.description)
        self.journaliser(f"Mise a jour de la tache : {self.titre}")

        self.description = nouvelle_description

    def afficher_historique(self):
        if not self._historique:
            print("Aucun historique.")
            return

        for i, entry in enumerate(self._historique, 1):
            print(f"\nVersion {i}:")
            print(f"  - Date : {entry['timestamp']}")
            print(f"  - Ancienne description : {entry['ancienne_description']}")

t = Tache("Preparer reunion", "Creer le plan initial")
t.mettre_a_jour("Ajouter les objectifs detailles")
t.mettre_a_jour("Inclure les documents en annexe")

t.afficher_historique()