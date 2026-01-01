"""
Gestionnaire des 2 MODES (Prédictif + Réactif)
Auteur: BUT 2 - R3.02 DEVEFF - PRJ 01
Date: 12/2025

VA: Coordination Prédictif + Réactif
"""

from typing import Dict
from modes import ModePredictif, ModeReactif


class GestionnaireRuptures:
    """Orchestre les 2 MODES"""
    
    def __init__(self, lambda_demande: float = 4.5,
                 niveau_service: float = 0.95,
                 parametres_delai: Dict = None):
        """Initialise gestionnaire avec 2 modes"""
        if parametres_delai is None:
            parametres_delai = {
                'min_delai': 2,
                'mode_delai': 4,
                'max_delai': 7
            }
        
        self._afficher_entete()
        
        self.mode_predictif = ModePredictif(
            lambda_demande, niveau_service
        )
        
        print()
        
        self.mode_reactif = ModeReactif(
            parametres_delai['min_delai'],
            parametres_delai['mode_delai'],
            parametres_delai['max_delai']
        )
        
        self._afficher_confirmation()
    
    @staticmethod
    def _afficher_entete() -> None:
        """Affiche entête initialisation"""
        print("\n" + "="*60)
        print("GESTIONNAIRE DES 2 MODES".center(60))
        print("="*60 + "\n")
    
    @staticmethod
    def _afficher_confirmation() -> None:
        """Affiche confirmation initialisation"""
        print("\n✓ Les 2 modes opérationnels\n")
