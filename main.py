"""
Point d'entrée du système de gestion des stocks
Auteur: BUT 2 - R3.02 DEVEFF - PRJ 01
Date: 12/2025
Version: 3.0 FINALE (Architecture Modulaire)

Lancement: python main.py
"""

from systeme import SystemeGestionStock


def main():
    """Point d'entrée principal du programme"""
    systeme = SystemeGestionStock(
        lambda_demande=4.5,
        niveau_service=0.95
    )
    systeme.menu_principal()


if __name__ == "__main__":
    main()
