"""
Système principal de gestion des stocks
Auteur: BUT 2 - R3.02 DEVEFF - PRJ 01  
Date: 12/2025
Version: 3.0 FINALE (Architecture Modulaire)

VA: Orchestration complète des 2 MODES
"""

from typing import Dict
from gestionnaires import (
    GestionStock,
    GestionAlarmes,
    GestionnaireColis,
    GestionnaireRuptures
)


class SystemeGestionStock:
    """Système principal avec 2 MODES"""
    
    def __init__(self, lambda_demande: float = 4.5,
                 niveau_service: float = 0.95):
        """Initialise système avec 2 modes"""
        self._afficher_entete()
        self._initialiser_composants()
        self._initialiser_gestionnaire_ruptures(
            lambda_demande, niveau_service
        )
        self._charger_stock_initial()
    
    @staticmethod
    def _afficher_entete() -> None:
        """Affiche entête système"""
        print("\n" + "="*60)
        print("SYSTÈME GESTION STOCK v3.0".center(60))
        print("Architecture 2 MODES - Modulaire".center(60))
        print("="*60 + "\n")
    
    def _initialiser_composants(self) -> None:
        """Initialise composants de base"""
        self.stock = GestionStock()
        self.alarmes = GestionAlarmes()
        self.gestionnaire_colis = GestionnaireColis(self.stock)
    
    def _initialiser_gestionnaire_ruptures(self, lambda_d: float,
                                          niveau: float) -> None:
        """Initialise gestionnaire des 2 modes"""
        parametres_delai = {
            'min_delai': 2,
            'mode_delai': 4,
            'max_delai': 7
        }
        
        self.gestionnaire_ruptures = GestionnaireRuptures(
            lambda_demande=lambda_d,
            niveau_service=niveau,
            parametres_delai=parametres_delai
        )
    
    def _charger_stock_initial(self) -> None:
        """Charge stock initial"""
        stock_initial = "A1, A1, A2, A3, B1, B2, B2, B3, C1, C2"
        self.stock.ajouter_batch(stock_initial)
        print("✓ Stock initial chargé\n")
    
    def appliquer_mode_predictif(self) -> None:
        """Applique MODE 1 (PRÉDICTIF)"""
        self._afficher_entete_mode1()
        
        for prod_id, qte in self.stock.compteur.items():
            self._analyser_produit(prod_id, qte)
    
    @staticmethod
    def _afficher_entete_mode1() -> None:
        """Affiche entête MODE 1"""
        print("\n" + "█"*60)
        print("MODE 1 : ANALYSE PRÉDICTIVE (Poisson)".center(60))
        print("█"*60 + "\n")
    
    def _analyser_produit(self, prod_id: str, qte: int) -> None:
        """Analyse un produit avec mode prédictif"""
        mode_pred = self.gestionnaire_ruptures.mode_predictif
        analyse = mode_pred.analyser_stock(prod_id, qte)
        
        if analyse['besoin_alarme']:
            self._traiter_alarme_predictive(prod_id, qte, analyse)
    
    def _traiter_alarme_predictive(self, prod_id: str, 
                                   qte: int, analyse: Dict) -> None:
        """Traite alarme prédictive"""
        proba = analyse['probabilite_rupture']
        urgence = analyse['niveau_urgence']
        
        print(f"🔮 {prod_id}: {qte} unités "
              f"(Risque: {proba:.0%}, Urgence: {urgence})")
        
        if not self.alarmes.est_plein():
            self.alarmes.ajouter_alarme(prod_id, analyse)
            print("   → Alarme préventive créée")
        else:
            self._gerer_saturation_alarmes()
    
    def _gerer_saturation_alarmes(self) -> None:
        """Gère saturation système alarmes"""
        print("   ⚠️  Système alarmes saturé")
        print("   Traitement alarme la plus ancienne...")
        alarme = self.alarmes.traiter_plus_ancienne()
        if alarme:
            print(f"   ✓ Alarme {alarme.produit_id} traitée")
    
    def appliquer_mode_reactif(self, produit_id: str) -> None:
        """Applique MODE 2 (RÉACTIF)"""
        mode_react = self.gestionnaire_ruptures.mode_reactif
        resultat = mode_react.traiter_rupture(
            produit_id, self.stock, preference='auto'
        )
        print(resultat)
    
    def menu_principal(self) -> None:
        """Interface console interactive"""
        while True:
            self._afficher_menu()
            choix = input("\nChoix: ").strip()
            
            if not self._traiter_choix(choix):
                break
    
    @staticmethod
    def _afficher_menu() -> None:
        """Affiche menu principal"""
        print("\n" + "=" * 60)
        print("SYSTÈME GESTION STOCK v3.0".center(60))
        print("=" * 60)
        print("1. Ajouter produits")
        print("2. Créer colis")
        print("3. Afficher stock")
        print("4. Afficher alarmes")
        print("5. MODE 1: Analyse prédictive (Poisson)")
        print("6. MODE 2: Traiter rupture (Réactif)")
        print("7. Quitter")
    
    def _traiter_choix(self, choix: str) -> bool:
        """Traite choix menu"""
        actions = {
            "1": self._menu_ajout,
            "2": self._menu_colis,
            "3": lambda: print(self.stock.afficher_stock()),
            "4": lambda: print(self.alarmes.print_alarmes()),
            "5": self.appliquer_mode_predictif,
            "6": self._menu_mode_reactif,
            "7": lambda: print("Au revoir!")
        }
        
        action = actions.get(choix)
        if action:
            action()
            return choix != "7"
        return True
    
    def _menu_ajout(self) -> None:
        """Menu ajout produits"""
        print("\nFormat: A1, B2, C3 (séparés par virgules)")
        chaine = input("Produits à ajouter: ").strip()
        if chaine:
            produits = self.stock.ajouter_batch(chaine)
            print(f"✓ {len(produits)} produits ajoutés")
    
    def _menu_colis(self) -> None:
        """Menu création colis"""
        print("\nFormat: A1, B2, C3 (séparés par virgules)")
        chaine = input("Produits pour colis: ").strip()
        if chaine:
            colis = self.gestionnaire_colis.creer_colis(chaine)
            if colis:
                print(colis.afficher())
    
    def _menu_mode_reactif(self) -> None:
        """Menu mode réactif"""
        prod_id = input("ID produit en rupture: ").strip()
        self.appliquer_mode_reactif(prod_id)
