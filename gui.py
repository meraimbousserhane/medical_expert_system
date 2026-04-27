# gui.py
import collections
import collections.abc

collections.Mapping = collections.abc.Mapping
collections.MutableMapping = collections.abc.MutableMapping

import customtkinter as ctk
from experta import KnowledgeEngine, Rule, Fact, NOT


class Patient(Fact):
    pass


class ExpertMedical(KnowledgeEngine):
    
    @Rule(Patient(fievre="oui", toux="oui", mal_de_tete="oui", fatigue="oui"))
    def grippe(self):
        self.afficher_diagnostic("🦠 GRIPPE", "Repos complet, boissons chaudes, antalgiques")
        self.declare(Fact(diagnostic_trouve=True))
    
    @Rule(Patient(toux="oui", eternuement="oui"))
    def rhume(self):
        self.afficher_diagnostic("🤧 RHUME", "Boissons chaudes, miel au citron, repos")
        self.declare(Fact(diagnostic_trouve=True))
    
    @Rule(Patient(fatigue="oui", mal_de_tete="oui"), NOT(Patient(fievre="oui")))
    def fatigue(self):
        self.afficher_diagnostic("😴 FATIGUE", "Sommeil suffisant (7-8 heures)")
        self.declare(Fact(diagnostic_trouve=True))
    
    @Rule(NOT(Fact(diagnostic_trouve=True)), salience=-1)
    def aucun(self):
        self.afficher_diagnostic("❌ AUCUN DIAGNOSTIC", "Consultez un médecin spécialiste", est_erreur=True)
    
    def afficher_diagnostic(self, titre, traitement, est_erreur=False):
        """Affiche le résultat dans la zone de texte"""
        if est_erreur:
            couleur = "red"
        else:
            couleur = "green"
        
        self.zone_texte.configure(state="normal")
        self.zone_texte.insert("end", "═" * 40 + "\n")
        self.zone_texte.insert("end", f"🩺 {titre}\n", couleur)
        self.zone_texte.insert("end", f"💊 {traitement}\n")
        self.zone_texte.insert("end", "═" * 40 + "\n\n")
        self.zone_texte.configure(state="disabled")
        self.zone_texte.see("end")


class ApplicationMedicale:
    def __init__(self):
      
        ctk.set_appearance_mode("dark")      # dark ou light
        ctk.set_default_color_theme("blue")  # blue, green, dark-blue
        
      
        self.fenetre = ctk.CTk()
        self.fenetre.title("🩺 SYSTÈME EXPERT MÉDICAL")
        self.fenetre.geometry("650x750")
        self.fenetre.resizable(False, False)
        
     
        titre = ctk.CTkLabel(
            self.fenetre,
            text="🩺 SYSTÈME EXPERT MÉDICAL 🩺",
            font=("Arial", 24, "bold")
        )
        titre.pack(pady=20)
        
        cadre_symptomes = ctk.CTkFrame(self.fenetre)
        cadre_symptomes.pack(pady=15, padx=30, fill="x")
        
        ctk.CTkLabel(
            cadre_symptomes,
            text="📋 Sélectionnez vos symptômes :",
            font=("Arial", 16, "bold")
        ).pack(pady=10)
        
      
        self.symptomes = {}
        
        symptomes_liste = [
            ("🌡️ Fièvre", "fievre"),
            ("🤧 Toux", "toux"),
            ("🤕 Mal de tête", "mal_de_tete"),
            ("😴 Fatigue", "fatigue"),
            ("😤 Éternuement", "eternuement")
        ]
        
        for label, cle in symptomes_liste:
            var = ctk.StringVar(value="non")
            self.symptomes[cle] = var
            cadre = ctk.CTkFrame(cadre_symptomes)
            cadre.pack(pady=5, padx=20, fill="x")
            ctk.CTkCheckBox(
                cadre,
                text=label,
                variable=var,
                onvalue="oui",
                offvalue="non",
                font=("Arial", 14)
            ).pack(side="left", padx=10)
        
      
        cadre_boutons = ctk.CTkFrame(self.fenetre)
        cadre_boutons.pack(pady=20)
        
   
        ctk.CTkButton(
            cadre_boutons,
            text="🔍 DIAGNOSTIQUER",
            command=self.diagnostiquer,
            width=200,
            height=45,
            font=("Arial", 14, "bold")
        ).pack(side="left", padx=15)
        
     
        ctk.CTkButton(
            cadre_boutons,
            text="🗑️ EFFACER",
            command=self.effacer,
            width=150,
            height=45,
            font=("Arial", 14),
            fg_color="gray",
            hover_color="darkgray"
        ).pack(side="left", padx=15)
        
     
        ctk.CTkButton(
            cadre_boutons,
            text="❌ QUITTER",
            command=self.fenetre.quit,
            width=150,
            height=45,
            font=("Arial", 14),
            fg_color="red",
            hover_color="darkred"
        ).pack(side="left", padx=15)
        
       
        self.zone_texte = ctk.CTkTextbox(
            self.fenetre,
            width=550,
            height=280,
            font=("Consolas", 12)
        )
        self.zone_texte.pack(pady=20, padx=30)
        
     
        self.zone_texte.insert("end", "👋 Bienvenue dans le système expert médical !\n\n")
        self.zone_texte.insert("end", "1️⃣ Sélectionnez vos symptômes\n")
        self.zone_texte.insert("end", "2️⃣ Cliquez sur DIAGNOSTIQUER\n")
        self.zone_texte.insert("end", "3️⃣ Consultez le résultat\n\n")
        self.zone_texte.insert("end", "🏥 Ce diagnostic est préliminaire.\n")
        self.zone_texte.configure(state="disabled")
        
      
        self.zone_texte.tag_config("green", foreground="#00FF00")
        self.zone_texte.tag_config("red", foreground="#FF5555")
    
    def diagnostiquer(self):
        """Lance le diagnostic"""
        # Vider la zone de texte
        self.zone_texte.configure(state="normal")
        self.zone_texte.delete("1.0", "end")
        
        # Afficher les symptômes sélectionnés
        symptomes_actifs = [cle for cle, var in self.symptomes.items() if var.get() == "oui"]
        
        self.zone_texte.insert("end", "📊 SYMPTÔMES DÉTECTÉS :\n", "green")
        for s in symptomes_actifs:
            self.zone_texte.insert("end", f"  ✓ {s}\n")
        
        if not symptomes_actifs:
            self.zone_texte.insert("end", "  Aucun symptôme sélectionné\n\n")
        else:
            self.zone_texte.insert("end", "\n")
        
        self.zone_texte.insert("end", "🔍 ANALYSE EN COURS...\n\n")
        self.zone_texte.see("end")
        self.fenetre.update()
        
        # Créer le moteur et ajouter les faits
        moteur = ExpertMedical()
        moteur.reset()
        moteur.zone_texte = self.zone_texte  # Pour que les règles puissent écrire
        
        # Ajouter les symptômes comme faits
        moteur.declare(Patient(
            fievre=self.symptomes["fievre"].get(),
            toux=self.symptomes["toux"].get(),
            mal_de_tete=self.symptomes["mal_de_tete"].get(),
            fatigue=self.symptomes["fatigue"].get(),
            eternuement=self.symptomes["eternuement"].get()
        ))
        
        # Lancer le diagnostic
        moteur.run()
        
        # Rappel médical
        self.zone_texte.insert("end", "\n🏥 Rappel : Consultez toujours votre médecin.\n")
        self.zone_texte.configure(state="disabled")
    
    def effacer(self):
        """Efface la zone de texte et remet une carte vide"""
        self.zone_texte.configure(state="normal")
        self.zone_texte.delete("1.0", "end")
        self.zone_texte.insert("end", "✅ Tout a été effacé.\n")
        self.zone_texte.insert("end", "Sélectionnez de nouveaux symptômes et cliquez sur DIAGNOSTIQUER.\n")
        self.zone_texte.configure(state="disabled")
    
    def lancer(self):
        """Démarre l'application"""
        self.fenetre.mainloop()

# ========== Point d'entrée ==========
if __name__ == "__main__":
    app = ApplicationMedicale()
    app.lancer()