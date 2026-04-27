# utils.py


def afficher_accueil():
    
    print("\n" + "="*50)
    print("    🩺 SYSTÈME EXPERT MÉDICAL 🩺")
    print("="*50)
    print("\nRépondez par oui ou non aux questions suivantes :\n")


def recueillir_symptomes():
   
    symptomes = {
        "fievre": input("1. Avez-vous de la fièvre ? (oui/non): ").lower(),
        "toux": input("2. Avez-vous de la toux ? (oui/non): ").lower(),
        "mal_de_tete": input("3. Avez-vous mal à la tête ? (oui/non): ").lower(),
        "fatigue": input("4. Vous sentez-vous fatigué(e) ? (oui/non): ").lower(),
        "eternuement": input("5. Éternuez-vous fréquemment ? (oui/non): ").lower()
    }
    return symptomes


def afficher_diagnostic_en_cours():
   
    print("\n🔍 Analyse des symptômes et diagnostic en cours...")


def afficher_rappel_medical():
   
    print("\n🏥 Rappel : Ce diagnostic est uniquement préliminaire, consultez toujours votre médecin")


def valider_reponse(reponse):
   
    return reponse in ["oui", "non"]