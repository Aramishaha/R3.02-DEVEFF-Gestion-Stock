"""
MODE 1 : Gestion PRÉDICTIVE via loi de Poisson
Auteur: BUT 2 - R3.02 DEVEFF - PRJ 01
Date: 12/2025

VA: Anticipe ruptures AVANT qu'elles surviennent
"""

from typing import Dict
from modeles import CalculSeuil


class ModePredictif:
    """
    MODE 1 : Gestion PRÉDICTIVE via Poisson
    VA: Anticipe ruptures AVANT qu'elles surviennent
    """
    
    def __init__(self, lambda_demande: float = 4.5, 
                 niveau_service: float = 0.95):
        """Initialise mode prédictif"""
        self.lambda_demande = lambda_demande
        self.niveau_service = niveau_service
        self.seuil_optimal = CalculSeuil.seuil_optimal(
            lambda_demande, 
            niveau_service
        )
        self._afficher_initialisation()
    
    def _afficher_initialisation(self) -> None:
        """Affiche paramètres initialisation"""
        print("📊 MODE 1 (PRÉDICTIF) initialisé:")
        print(f"   Seuil optimal: {self.seuil_optimal} unités")
        print(f"   λ demande: {self.lambda_demande}")
        print(f"   Niveau service: {self.niveau_service:.0%}")
    
    def analyser_stock(self, produit_id: str, 
                      quantite_actuelle: int) -> Dict:
        """
        Analyse prédictive complète
        VA: Décision éclairée par probabilités
        """
        p_rupture = self._calculer_proba_rupture(quantite_actuelle)
        besoin_alarme = self._evaluer_besoin_alarme(quantite_actuelle)
        niveau_urgence = self._categoriser_urgence(p_rupture)
        action = self._recommander_action(p_rupture)
        
        analyse_data = {
            'p_rupture': p_rupture,
            'besoin_alarme': besoin_alarme,
            'niveau_urgence': niveau_urgence,
            'action': action
        }
        
        return self._construire_analyse(
            produit_id, quantite_actuelle, analyse_data
        )
    
    def _calculer_proba_rupture(self, quantite: int) -> float:
        """Calcule probabilité rupture"""
        return CalculSeuil.proba_rupture(
            quantite, 
            self.lambda_demande
        )
    
    def _evaluer_besoin_alarme(self, quantite: int) -> bool:
        """Évalue si alarme nécessaire"""
        return quantite < self.seuil_optimal
    
    @staticmethod
    def _categoriser_urgence(proba_rupture: float) -> str:
        """Catégorise niveau urgence"""
        if proba_rupture < 0.20:
            return "FAIBLE"
        if proba_rupture < 0.50:
            return "MODÉRÉ"
        if proba_rupture < 0.80:
            return "ÉLEVÉ"
        
        return "CRITIQUE"
    
    @staticmethod
    def _recommander_action(proba_rupture: float) -> str:
        """Recommande action selon probabilité"""
        if proba_rupture < 0.20:
            return "Surveillance normale"
        if proba_rupture < 0.50:
            return "Prévoir réapprovisionnement"
        if proba_rupture < 0.80:
            return "Réappro sous 48h"
        
        return "🚨 RÉAPPRO URGENT"
    
    def _construire_analyse(self, produit_id: str, quantite: int,
                           analyse_data: Dict) -> Dict:
        """Construit dictionnaire analyse"""
        return {
            'produit_id': produit_id,
            'quantite_actuelle': quantite,
            'seuil_optimal': self.seuil_optimal,
            'probabilite_rupture': analyse_data['p_rupture'],
            'besoin_alarme': analyse_data['besoin_alarme'],
            'niveau_urgence': analyse_data['niveau_urgence'],
            'action_recommandee': analyse_data['action'],
            'mode': 'PRÉDICTIF'
        }
    
    def obtenir_seuil(self) -> int:
        """Retourne seuil optimal calculé"""
        return self.seuil_optimal
