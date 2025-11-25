# utils.py
import random
from entities import Joueur
# Exemple de fonction utilitaire 
def generer_joueur_aleatoire(base_nom: str) -> Joueur:
    """
    Génère un joueur avec des stats aléatoires (pour l'initialisation ).
    """
    force = random.randint(60, 90)
    precision = random.randint(60, 90)
    endurance = random.randint(80, 100)
    return Joueur(base_nom, force, precision, endurance)

def formater_action(minute: int, joueur: str, action: str, resultat: str) -> str:
    """
    Formate l'action en une phrase courte et lisible .
    """
    return f"[{minute}'] {joueur} {action} -> {resultat}"

# D'autres fonctions utilitaires pour la lecture/écriture JSON (sauvegarde) 
# ou le logging iraient ici.