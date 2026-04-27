# main.py (نسخة مبسطة)
import collections
import collections.abc

collections.Mapping = collections.abc.Mapping
collections.MutableMapping = collections.abc.MutableMapping

import sys

if __name__ == "__main__":
    print("Choisissez le mode :")
    print("1 - Interface Graphique (GUI)")
    print("2 - Terminal")
    
    choix = input("Votre choix (1/2) : ")
    
    if choix == "1":
        from gui import ApplicationMedicale
        app = ApplicationMedicale()
        app.lancer()
    elif choix == "2":
        from utils import afficher_accueil, recueillir_symptomes
        from rules import ExpertMedical
        from facts import Patient
        
        afficher_accueil()
        moteur = ExpertMedical()
        moteur.reset()
        
        symptomes = recueillir_symptomes()
        
        moteur.declare(Patient(
            fievre=symptomes["fievre"],
            toux=symptomes["toux"],
            mal_de_tete=symptomes["mal_de_tete"],
            fatigue=symptomes["fatigue"],
            eternuement=symptomes["eternuement"]
        ))
        
        moteur.run()
    else:
        print("Choix invalide")