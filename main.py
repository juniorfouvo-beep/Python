# main.py

from entities import Joueur, Equipe
from utils import generer_joueur_aleatoire, formater_action
import random

def simuler_action(equipe_attaque: Equipe, equipe_defense: Equipe, minute: int):
    """
    Simule une seule action de jeu. Logique de jeu de base .
    """
    
    acteur = equipe_attaque.selectionner_acteur()
    
    # 60% chance de tenter une passe, 40% chance de tenter un tir (simplifié)
    if random.random() < 0.6:
        # Tente une passe 
        if acteur.action_passer():
            resultat = "Passe réussie."
            # Le jeu continue avec l'attaque, mais fatigue le joueur
            acteur.subir_fatigue(5) 
        else:
            # Passe interceptée 
            resultat = "Passe interceptée ! Possession perdue."
            # Changement de possession
            equipe_attaque, equipe_defense = equipe_defense, equipe_attaque 
    else:
        # Tente un tir 
        if acteur.action_tirer():
            # But ! 
            equipe_attaque.ajouter_but()
            resultat = f"GOOOOOL ! {acteur.nom} marque !"
            # La confiance monte 
            acteur.confiance = min(100, acteur.confiance + 10)
        else:
            # Tir manqué
            resultat = "Tir manqué, hors cadre."
            # La confiance baisse légèrement
            acteur.confiance = max(0, acteur.confiance - 5)
            
        # Fatigue du tir 
        acteur.subir_fatigue(10)

    # Affichage de l'événement 
    print(formater_action(minute, acteur.nom, "tente une action", resultat))
    return equipe_attaque, equipe_defense # Retourne les équipes après éventuel changement de possession

def simuler_match(equipe1: Equipe, equipe2: Equipe, duree_minutes: int = 90):
    """
    Boucle principale du match .
    """
    print(f"⚽ Début du match : {equipe1.nom} vs {equipe2.nom}")
    
    possession = random.choice([equipe1, equipe2])
    print(f"Possession initiale : {possession.nom}")

    for minute in range(1, duree_minutes + 1):
        if minute % 45 == 0 and minute < duree_minutes:
            print("\n--- MI-TEMPS ---")
            print(f"Score : {equipe1.nom} {equipe1.score} - {equipe2.score} {equipe2.nom}")
            # Ajouter ici la logique de repos et ajustements 
            input("Appuyez sur Entrée pour continuer...") # Mode pas-à-pas 
            print("\n")
        
        # Le jeu utilise des séquences d'actions (contres, relances) 
        # Ici, on simplifie à 1 action par minute
        
        equipe_attaquante = possession
        equipe_defendante = equipe2 if possession == equipe1 else equipe1
        
        # Simuler l'action et mettre à jour la possession
        nouvelle_attaque, nouvelle_defense = simuler_action(equipe_attaquante, equipe_defendante, minute)
        
        # Mettre à jour la possession
        if nouvelle_attaque.nom != equipe_attaquante.nom:
             possession = nouvelle_defense
        else:
             possession = nouvelle_attaque # Rester avec le même objet en cas de non-changement

    # Fin du match 
    print("\n--- FIN DU MATCH ---")
    print(f"Score final : {equipe1.nom} {equipe1.score} - {equipe2.score} {equipe2.nom}")
    print("\nStatistiques des joueurs (simplifiées) :")
    for joueur in equipe1.joueurs_actifs + equipe2.joueurs_actifs:
         print(f"  {joueur}")


if __name__ == "__main__":
    # --- Création des entités ---
    
    # Création des joueurs de l'équipe 1 (Team France)
    joueurs_fr = [
        Joueur("Griezmann", 85, 90, 95), 
        Joueur("Mbappe", 90, 85, 98), 
        generer_joueur_aleatoire("Rabiot"), 
        generer_joueur_aleatoire("Kounde"),
        # ... 18 autres joueurs générés ou définis 
    ]
    # Assurer d'avoir 22 joueurs pour l'exemple (11 titulaires + 11 réserves)
    while len(joueurs_fr) < 22:
        joueurs_fr.append(generer_joueur_aleatoire(f"Réserviste_FR_{len(joueurs_fr)}"))

    # Création des joueurs de l'équipe 2 (Team Espagne)
    joueurs_es = [
        Joueur("Gavi", 80, 88, 92), 
        Joueur("Pedri", 82, 91, 90), 
        generer_joueur_aleatoire("Morata"), 
        generer_joueur_aleatoire("Carvajal"),
        # ... 18 autres joueurs générés ou définis
    ]
    while len(joueurs_es) < 22:
        joueurs_es.append(generer_joueur_aleatoire(f"Réserviste_ES_{len(joueurs_es)}"))


    # Création des équipes
    equipe_france = Equipe("France", joueurs_fr)
    equipe_espagne = Equipe("Espagne", joueurs_es)

    # --- Lancement de la simulation ---
    simuler_match(equipe_france, equipe_espagne, duree_minutes=10) # 10 min pour un test rapide