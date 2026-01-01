"""
MODE 2 : Gestion RÉACTIVE avec 2 stratégies
Auteur: BUT 2 - R3.02 DEVEFF - PRJ 01
Date: 12/2025

VA: Traite ruptures effectives
Stratégies: Backorder (loi Triangulaire) + Substitution
"""

from datetime import datetime
from typing import Dict, List
from modeles import EstimationDelai


class StrategieBackorder:
    """
    Stratégie 2.1 : Backorder avec estimation
    VA: Transparence via loi Triangulaire
    """
    
    def __init__(self, min_delai: float, mode_delai: float,
                 max_delai: float):
        """Initialise avec modèle délai"""
        self.commandes_attente = []
        self.modele_delai = EstimationDelai(
            min_delai, mode_delai, max_delai
        )
        self.min_delai = min_delai
        self.max_delai = max_delai
    
    def traiter(self, produit_id: str) -> str:
        """Enregistre backorder avec estimation"""
        delai_moyen = self.modele_delai.delai_moyen()
        delai_90 = self.modele_delai.delai_percentile(0.90)
        
        self._enregistrer_commande(produit_id, delai_moyen, delai_90)
        
        return self._formater_message(
            produit_id, delai_moyen, delai_90
        )
    
    def _enregistrer_commande(self, produit_id: str, 
                             delai_moyen: float, delai_90: float) -> None:
        """Enregistre commande en attente"""
        commande = {
            'produit_id': produit_id,
            'date_commande': datetime.now(),
            'delai_moyen': delai_moyen,
            'delai_90%': delai_90
        }
        self.commandes_attente.append(commande)
    
    def _formater_message(self, produit_id: str, 
                         delai_moyen: float, delai_90: float) -> str:
        """Formate message backorder"""
        lignes = [
            f"\n📋 BACKORDER créé pour {produit_id}",
            f"   Délai moyen:     {delai_moyen:.1f} jours",
            f"   Confiance 90%:   avant {delai_90:.1f} jours",
            f"   Pire scénario:   {self.max_delai} jours",
            f"   En attente:      {len(self.commandes_attente)}"
        ]
        return "\n".join(lignes)
    
    def obtenir_nb_commandes(self) -> int:
        """Retourne nombre commandes en attente"""
        return len(self.commandes_attente)


class StrategieSubstitution:
    """
    Stratégie 2.2 : Substitution alternative
    VA: Solution immédiate via stock
    """
    
    def traiter(self, produit_id: str, stock) -> str:
        """Cherche et propose alternatives"""
        type_prod = produit_id[0]
        volume = int(produit_id[1:])
        
        alternatives = self._rechercher_alternatives(
            stock, type_prod, volume
        )
        alternatives_triees = self._trier_alternatives(alternatives)
        
        return self._formater_reponse(
            produit_id, type_prod, alternatives_triees
        )
    
    def _rechercher_alternatives(self, stock, type_prod: str,
                                volume: int) -> List:
        """Recherche alternatives disponibles"""
        alternatives = []
        for pid, qte in stock.compteur.items():
            if self._est_alternative_valide(pid, type_prod, qte):
                alt = self._creer_alternative(pid, volume, qte)
                alternatives.append(alt)
        return alternatives
    
    @staticmethod
    def _est_alternative_valide(pid: str, 
                               type_prod: str, qte: int) -> bool:
        """Vérifie si produit est alternative valide"""
        return pid[0] == type_prod and qte > 0
    
    @staticmethod
    def _creer_alternative(pid: str, 
                          volume: int, qte: int) -> Dict:
        """Crée dictionnaire alternative"""
        vol_alt = int(pid[1:])
        ecart = abs(vol_alt - volume)
        return {
            'id': pid,
            'volume': vol_alt,
            'ecart': ecart,
            'quantite': qte
        }
    
    @staticmethod
    def _trier_alternatives(alternatives: List) -> List:
        """Trie par proximité volume"""
        return sorted(alternatives, key=lambda alt: alt['ecart'])
    
    def _formater_reponse(self, produit_id: str, 
                         type_prod: str, alternatives: List) -> str:
        """Formate réponse substitution"""
        if alternatives:
            return self._formater_avec_alternatives(
                produit_id, alternatives
            )
        
        return self._formater_sans_alternatives(
            produit_id, type_prod
        )
    
    def _formater_avec_alternatives(self, produit_id: str,
                                   alternatives: List) -> str:
        """Formate message avec alternatives"""
        lignes = [
            f"\n🔄 SUBSTITUTION pour {produit_id}",
            "   Alternatives (par préférence):"
        ]
        
        for rang, alt in enumerate(alternatives[:3], 1):
            ligne_alt = self._formater_alternative(rang, alt)
            lignes.append(ligne_alt)
        
        lignes.append(f"   → Recommandation: {alternatives[0]['id']}")
        return "\n".join(lignes)
    
    @staticmethod
    def _formater_alternative(rang: int, alt: Dict) -> str:
        """Formate ligne alternative"""
        return (f"   {rang}. {alt['id']} "
               f"(vol={alt['volume']}, écart={alt['ecart']}, "
               f"stock={alt['quantite']})")
    
    @staticmethod
    def _formater_sans_alternatives(produit_id: str,
                                   type_prod: str) -> str:
        """Formate message sans alternatives"""
        return (f"\n❌ SUBSTITUTION impossible pour {produit_id}\n"
               f"   Aucun produit type '{type_prod}' disponible")
    
    @staticmethod
    def verifier_substituts(produit_id: str, stock) -> bool:
        """Vérifie si substituts disponibles"""
        type_prod = produit_id[0]
        for pid, qte in stock.compteur.items():
            if pid[0] == type_prod and qte > 0 and pid != produit_id:
                return True
        return False


class ModeReactif:
    """MODE 2 : Gestion RÉACTIVE"""
    
    def __init__(self, min_delai: float = 2, mode_delai: float = 4,
                 max_delai: float = 7):
        """Initialise mode réactif"""
        self.backorder = StrategieBackorder(
            min_delai, mode_delai, max_delai
        )
        self.substitution = StrategieSubstitution()
        self._afficher_initialisation()
    
    @staticmethod
    def _afficher_initialisation() -> None:
        """Affiche paramètres initialisation"""
        print("⚡ MODE 2 (RÉACTIF) initialisé:")
        print("   Stratégie 2.1: Backorder (Triangulaire)")
        print("   Stratégie 2.2: Substitution")
    
    def traiter_rupture(self, produit_id: str, stock,
                       preference: str = 'auto') -> str:
        """Traite rupture selon stratégie"""
        self._afficher_entete(produit_id)
        
        if preference == 'auto':
            return self._choix_automatique(produit_id, stock)
        
        if preference == 'backorder':
            return self.backorder.traiter(produit_id)
        
        return self.substitution.traiter(produit_id, stock)
    
    @staticmethod
    def _afficher_entete(produit_id: str) -> None:
        """Affiche entête mode réactif"""
        print(f"\n{'='*50}")
        print(f"MODE 2 (RÉACTIF) - Rupture {produit_id}")
        print(f"{'='*50}")
    
    def _choix_automatique(self, produit_id: str, stock) -> str:
        """Choix automatique stratégie"""
        if self._substituts_disponibles(produit_id, stock):
            print("Stratégie: SUBSTITUTION (substituts dispo)")
            return self.substitution.traiter(produit_id, stock)
        
        print("Stratégie: BACKORDER (pas de substituts)")
        return self.backorder.traiter(produit_id)
    
    @staticmethod
    def _substituts_disponibles(produit_id: str, stock) -> bool:
        """Vérifie disponibilité substituts"""
        type_prod = produit_id[0]
        for pid, qte in stock.compteur.items():
            if pid[0] == type_prod and qte > 0 and pid != produit_id:
                return True
        return False
    
    def obtenir_stats(self) -> Dict:
        """Retourne stats mode réactif"""
        return {
            'backorders': self.backorder.obtenir_nb_commandes(),
            'strategie_1': 'Backorder (Triangulaire)',
            'strategie_2': 'Substitution'
        }
