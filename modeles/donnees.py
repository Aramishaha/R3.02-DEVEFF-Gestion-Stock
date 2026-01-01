"""
Classes de données pour la gestion des stocks
Auteur: BUT 2 - R3.02 DEVEFF - PRJ 01
Date: 12/2025

Contient:
- Produit: Représente un produit en stock
- Alarme: Représente une alerte de rupture
"""

from datetime import datetime
from typing import Dict, Optional


class Produit:  # pylint: disable=too-few-public-methods
    """
    Représente un produit en stock
    VA: Encapsule données avec horodatage FIFO
    """
    
    def __init__(self, type_prod: str, volume: int):
        """Initialise produit"""
        self.type = type_prod
        self.volume = volume
        self.id = f"{type_prod}{volume}"
        self.date_ajout = datetime.now()
    
    def __repr__(self) -> str:
        """Représentation lisible"""
        temps = self.date_ajout.strftime('%H:%M:%S')
        return f"{self.id}({temps})"


class Alarme:
    """
    Représente une alerte de rupture
    VA: Traçabilité avec analyse prédictive
    """
    
    def __init__(self, produit_id: str, 
                 analyse_predictive: Dict = None):
        """Initialise alarme"""
        self.produit_id = produit_id
        self.timestamp = datetime.now()
        self.traitee = False
        self.analyse = analyse_predictive or {}
    
    def __repr__(self) -> str:
        """Représentation lisible"""
        statut = "✓" if self.traitee else "⚠"
        temps = self.timestamp.strftime('%d/%m %H:%M')
        msg = f"{statut} {self.produit_id} ({temps})"
        
        if 'probabilite_rupture' in self.analyse:
            proba = self.analyse['probabilite_rupture']
            msg += f" Risque:{proba:.0%}"
        
        if 'niveau_urgence' in self.analyse:
            msg += f" [{self.analyse['niveau_urgence']}]"
        
        return msg
    
    def marquer_traitee(self) -> None:
        """Marque alarme comme traitée"""
        self.traitee = True
    
    def est_critique(self) -> bool:
        """
        Vérifie si alarme est critique
        VA: Priorisation traitement
        """
        if 'niveau_urgence' in self.analyse:
            return self.analyse['niveau_urgence'] == 'CRITIQUE'
        return False
