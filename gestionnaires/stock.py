"""
Gestion du stock de produits (FIFO)
Auteur: BUT 2 - R3.02 DEVEFF - PRJ 01
Date: 12/2025

VA: Centralise inventaire avec traçabilité
"""

from collections import deque
from typing import List, Optional
from modeles import Produit


class GestionStock:
    """
    Gère stock de produits en FIFO
    VA: Centralise inventaire avec traçabilité
    """
    
    def __init__(self):
        """Initialise stock vide"""
        self.produits = deque()
        self.compteur = {}
    
    def ajouter_produit(self, type_prod: str, volume: int) -> Produit:
        """Ajoute produit au stock (FIFO)"""
        produit = Produit(type_prod, volume)
        self.produits.append(produit)
        self._maj_compteur(produit.id, 1)
        return produit
    
    def ajouter_batch(self, chaine: str) -> List[Produit]:
        """Ajoute plusieurs produits via chaîne"""
        items = [item.strip() for item in chaine.split(',')]
        produits_ajoutes = []
        
        for item in items:
            if len(item) >= 2:
                produit = self._creer_produit_depuis_item(item)
                produits_ajoutes.append(produit)
        
        return produits_ajoutes
    
    def _creer_produit_depuis_item(self, item: str) -> Produit:
        """Crée produit depuis item texte"""
        type_prod = item[0]
        volume = int(item[1:])
        return self.ajouter_produit(type_prod, volume)
    
    def retirer_produit(self, produit_id: str) -> Optional[Produit]:
        """Retire plus ancien produit (FIFO)"""
        for index_prod, produit in enumerate(self.produits):
            if produit.id == produit_id:
                return self._extraire_produit(index_prod, produit_id)
        return None
    
    def _extraire_produit(self, index: int, produit_id: str) -> Produit:
        """Extrait produit de la file"""
        produit = self.produits[index]
        del self.produits[index]
        self._maj_compteur(produit_id, -1)
        return produit
    
    def get_quantite(self, produit_id: str) -> int:
        """Retourne quantité en stock"""
        return self.compteur.get(produit_id, 0)
    
    def _maj_compteur(self, produit_id: str, delta: int) -> None:
        """Met à jour compteur"""
        if produit_id not in self.compteur:
            self.compteur[produit_id] = 0
        self.compteur[produit_id] += delta
    
    def afficher_stock(self) -> str:
        """Affichage formaté du stock"""
        lignes = ["=" * 50, "ÉTAT DU STOCK", "=" * 50]
        
        for prod_id in sorted(self.compteur.keys()):
            qte = self.compteur[prod_id]
            lignes.append(f"  {prod_id}: {qte} unités")
        
        return "\n".join(lignes)
