# rules.py
import collections
import collections.abc

collections.Mapping = collections.abc.Mapping
collections.MutableMapping = collections.abc.MutableMapping

from experta import KnowledgeEngine, Rule, Fact, DefFacts, NOT
from facts import Patient

class ExpertMedical(KnowledgeEngine):
   
    
    @DefFacts()
    def faits_initiaux(self):
        
        if False:
            yield
    
  
    
    #  ـgrippe
    @Rule(Patient(fievre="oui", toux="oui", mal_de_tete="oui", fatigue="oui"))
    def diagnostiquer_grippe(self):
        """
        grippe 
        - fièvre = oui
        - toux = oui  
        - mal de tête = oui
        - fatigue = oui
        """
        print("\n" + "="*50)
        print("🩺 DIAGNOSTIC : Grippe (Influenza)")
        print("💊 Traitement : Repos complet, boissons chaudes, antalgiques")
        print("="*50)
        self.declare(Fact(diagnostic_trouve=True))
    
    # (rhume)
    @Rule(Patient(toux="oui", eternuement="oui"))
    def diagnostiquer_rhume(self):
        """
        rhume
        - toux = oui
        - eternuement = oui
        """
        print("\n" + "="*50)
        print("🩺 DIAGNOSTIC : Rhume (Common Cold)")
        print("💊 Traitement : Boissons chaudes, miel au citron, repos")
        print("="*50)
        self.declare(Fact(diagnostic_trouve=True))
    
    # (fatigue)
    @Rule(Patient(fatigue="oui", mal_de_tete="oui"), NOT(Patient(fievre="oui")))
    def diagnostiquer_fatigue(self):
        """
      fatigue 
        - fatigue = oui
        - mal de tête = oui
        - fièvre = non
        """
        print("\n" + "="*50)
        print("🩺 DIAGNOSTIC : Fatigue (Fatigue)")
        print("💊 Traitement : Sommeil suffisant (7-8 heures)")
        print("="*50)
        self.declare(Fact(diagnostic_trouve=True))
    
    # il n'a pas trouve
    @Rule(NOT(Fact(diagnostic_trouve=True)), salience=-1)
    def aucun_diagnostic(self):
        
       
        print("\n" + "="*50)
        print("❌ Aucun diagnostic trouvé avec précision")
        print("📞 Consultez un médecin spécialiste")
        print("="*50)