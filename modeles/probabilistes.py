"""
Modèles probabilistes pour la gestion des stocks
Auteur: BUT 2 - R3.02 DEVEFF - PRJ 01
Date: 12/2025

Contient:
- CalculSeuil: Calculs basés sur loi de Poisson
- EstimationDelai: Estimations via loi Triangulaire
"""

try:
    from scipy.stats import poisson, triang
    SCIPY_DISPONIBLE = True
except ImportError:
    SCIPY_DISPONIBLE = False
    print("⚠️  scipy non installé")


class CalculSeuil:
    """
    Calcule seuil optimal via loi de Poisson
    VA: Seuil justifié mathématiquement
    """
    
    @staticmethod
    def seuil_optimal(lambda_demande: float, 
                     niveau_service: float = 0.95) -> int:
        """
        Calcule seuil pour niveau service donné
        VA: Garantit satisfaction client calculée
        """
        if not SCIPY_DISPONIBLE:
            return 3
        
        seuil = 0
        proba_cumul = 0
        
        while proba_cumul < niveau_service:
            proba_cumul += poisson.pmf(seuil, lambda_demande)
            seuil += 1
        
        return seuil
    
    @staticmethod
    def proba_rupture(stock_actuel: int, 
                     lambda_demande: float) -> float:
        """
        Calcule probabilité de rupture
        VA: Anticipe risques avec précision
        """
        if not SCIPY_DISPONIBLE:
            return 0.5
        
        proba_ok = poisson.cdf(stock_actuel, lambda_demande)
        return 1 - proba_ok


class EstimationDelai:
    """
    Estime délais via loi triangulaire
    VA: Prévisions réalistes avec incertitude
    """
    
    def __init__(self, min_jours: float, mode_jours: float, 
                 max_jours: float):
        """Initialise avec bornes optimiste/probable/pessimiste"""
        self.min = min_jours
        self.mode = mode_jours
        self.max = max_jours
        self._init_distribution()
    
    def _init_distribution(self) -> None:
        """Initialise distribution triangulaire"""
        if SCIPY_DISPONIBLE:
            parametre_forme = self._calculer_parametre_forme()
            self.dist = triang(
                parametre_forme, 
                loc=self.min, 
                scale=self.max - self.min
            )
        else:
            self.dist = None
    
    def _calculer_parametre_forme(self) -> float:
        """Calcule paramètre c pour scipy"""
        numerateur = self.mode - self.min
        denominateur = self.max - self.min
        return numerateur / denominateur
    
    def delai_moyen(self) -> float:
        """Délai moyen = (min + mode + max) / 3"""
        return (self.min + self.mode + self.max) / 3
    
    def delai_percentile(self, percentile: float) -> float:
        """Délai pour percentile donné"""
        if SCIPY_DISPONIBLE:
            return self.dist.ppf(percentile)
        
        return self.min + percentile * (self.max - self.min)
