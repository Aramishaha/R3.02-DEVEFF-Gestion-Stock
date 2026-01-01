"""
Gestion des colis (empilement LIFO)
Auteur: BUT 2 - R3.02 DEVEFF - PRJ 01
Date: 12/2025

VA: Orchestration retrait + empilement
"""

from typing import List, Optional
from modeles import Produit


class Colis:
    """
    Représente colis avec empilement
    VA: Pile LIFO avec tri volume
    """
    
    def __init__(self):
        """Initialise colis vide"""
        self.pile = []
    
    def empiler(self, produit: Produit) -> None:
        """Ajoute produit en haut"""
        self.pile.append(produit)
    
    def afficher(self) -> str:
        """Affichage visuel du colis"""
        if not self.pile:
            return "Colis vide"
        
        lignes = ["=" * 50, "COLIS (dessus → bas)", "=" * 50]
        
        for rang, produit in enumerate(reversed(self.pile), 1):
            lignes.append(f"{rang}. {produit} [Vol: {produit.volume}]")
        
        return "\n".join(lignes)


class GestionnaireColis:
    """
    Gère création et assemblage colis
    VA: Orchestration retrait + empilement
    """
    
    def __init__(self, stock):
        """Initialise avec référence stock"""
        self.stock = stock
    
    def creer_colis(self, chaine_ids: str) -> Optional[Colis]:
        """Crée colis avec tri automatique"""
        ids = [pid.strip() for pid in chaine_ids.split(',')]
        produits = self._retirer_produits(ids)
        
        if not produits:
            return None
        
        return self._assembler_colis(produits)
    
    def verifier_disponibilite(self, chaine_ids: str) -> bool:
        """Vérifie si tous les produits sont disponibles"""
        ids = [pid.strip() for pid in chaine_ids.split(',')]
        
        for prod_id in ids:
            if self.stock.get_quantite(prod_id) == 0:
                return False
        
        return True
    
    def _retirer_produits(self, ids: List[str]) -> List[Produit]:
        """Retire produits du stock"""
        produits = []
        
        for prod_id in ids:
            produit = self.stock.retirer_produit(prod_id)
            if produit:
                produits.append(produit)
            else:
                print(f"⚠ Produit {prod_id} indisponible")
        
        return produits
    
    @staticmethod
    def _assembler_colis(produits: List[Produit]) -> Colis:
        """Assemble colis avec tri volume"""
        colis = Colis()
        produits_tries = sorted(
            produits, 
            key=lambda prod: prod.volume, 
            reverse=True
        )
        
        for produit in produits_tries:
            colis.empiler(produit)
        
        return colis
