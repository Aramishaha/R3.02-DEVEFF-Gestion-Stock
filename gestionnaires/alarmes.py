"""
Gestion des alarmes de rupture (max 3)
Auteur: BUT 2 - R3.02 DEVEFF - PRJ 01
Date: 12/2025

VA: Traitement chronologique FIFO
"""

from typing import List, Dict, Optional
from modeles import Alarme


class GestionAlarmes:
    """
    Gère alarmes de rupture (max 3)
    VA: Traitement chronologique FIFO
    """
    
    CAPACITE_MAX = 3
    
    def __init__(self):
        """Initialise système alarmes"""
        self.alarmes = [None] * self.CAPACITE_MAX
    
    def ajouter_alarme(self, produit_id: str, 
                      analyse: Dict = None) -> bool:
        """Ajoute alarme avec analyse"""
        for index_slot in range(self.CAPACITE_MAX):
            if self.alarmes[index_slot] is None:
                self.alarmes[index_slot] = Alarme(produit_id, analyse)
                return True
        return False
    
    def est_plein(self) -> bool:
        """Vérifie saturation"""
        return all(alarme is not None for alarme in self.alarmes)
    
    def print_alarmes(self) -> str:
        """Affiche alarmes par ordre chronologique"""
        alarmes_actives = self._extraire_alarmes_actives()
        alarmes_triees = self._trier_par_timestamp(alarmes_actives)
        
        return self._formater_affichage(alarmes_triees)
    
    def _extraire_alarmes_actives(self) -> List:
        """Extrait alarmes non nulles"""
        return [alarme for alarme in self.alarmes 
                if alarme is not None]
    
    @staticmethod
    def _trier_par_timestamp(alarmes: List) -> List:
        """Trie alarmes par timestamp"""
        return sorted(alarmes, key=lambda alarme: alarme.timestamp)
    
    def _formater_affichage(self, alarmes_triees: List) -> str:
        """Formate affichage alarmes"""
        lignes = ["=" * 50, "ALARMES (ordre chronologique)", "=" * 50]
        
        for rang, alarme in enumerate(alarmes_triees, 1):
            lignes.append(f"{rang}. {alarme}")
        
        places_libres = self.CAPACITE_MAX - len(alarmes_triees)
        lignes.append(f"\nPlaces libres: {places_libres}/3")
        
        return "\n".join(lignes)
    
    def traiter_plus_ancienne(self) -> Optional[Alarme]:
        """Traite alarme la plus ancienne (FIFO)"""
        alarme_min = None
        index_min = -1
        
        for index_slot, alarme in enumerate(self.alarmes):
            if self._doit_traiter(alarme, alarme_min):
                alarme_min = alarme
                index_min = index_slot
        
        return self._finaliser_traitement(alarme_min, index_min)
    
    @staticmethod
    def _doit_traiter(alarme: Optional[Alarme],
                     alarme_min: Optional[Alarme]) -> bool:
        """Vérifie si alarme doit être traitée"""
        if alarme is None or alarme.traitee:
            return False
        if alarme_min is None:
            return True
        return alarme.timestamp < alarme_min.timestamp
    
    def _finaliser_traitement(self, alarme: Optional[Alarme],
                             index: int) -> Optional[Alarme]:
        """Finalise traitement alarme"""
        if alarme:
            alarme.marquer_traitee()
            self.alarmes[index] = None
        return alarme
