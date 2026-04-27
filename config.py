# config.py



SYMPTOMES_ATTENDUS = ["fievre", "toux", "mal_de_tete", "fatigue", "eternuement"]


MESSAGES_DIAGNOSTIC = {
    "grippe": {
        "titre": "🩺 DIAGNOSTIC : Grippe (Influenza)",
        "traitement": "💊 Traitement : Repos complet, boissons chaudes, antalgiques"
    },
    "rhume": {
        "titre": "🩺 DIAGNOSTIC : Rhume (Common Cold)",
        "traitement": "💊 Traitement : Boissons chaudes, miel au citron, repos"
    },
    "fatigue": {
        "titre": "🩺 DIAGNOSTIC : Fatigue (Fatigue)",
        "traitement": "💊 Traitement : Sommeil suffisant (7-8 heures)"
    }
}


SEUIL_CONFIANCE = 0.7