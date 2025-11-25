# entities.py

import random

# --- Classe Joueur ---
class Joueur:
    """
    Représente un joueur de football avec ses attributs et méthodes.
    Attributs : endurance, precision, force, nom.
    """
    
    def __init__(self, nom: str, force: int, precision: int, endurance: int):
        # Initialisation des caractéristiques 
        self.nom = nom
        self.force = force
        self.precision = precision
        self.endurance = endurance # Géré par la méthode subir_fatigue 
        self.confiance = 50 # Initialisation d'un attribut dynamique
        self.est_blesse = False

    def calculer_competence(self, facteur_action: float) -> float:
        """
        Calcule la compétence effective pour une action, en tenant compte 
        de l'endurance et de la précision/force .
        """
        # Compétence basée sur la moyenne des stats pertinentes et l'endurance actuelle
        stat_principale = self.precision if facteur_action > 0 else self.force
        competence_base = (stat_principale + self.endurance) / 2.0
        
        # Le facteur d'action pourrait moduler si l'action est plus technique (précision)
        # ou physique (force).
        return competence_base * (1 + (self.confiance / 1000.0))

    def subir_fatigue(self, degats: int):
        """
        Réduit l'endurance du joueur et gère les seuils de substitution .
        """
        self.endurance = max(0, self.endurance - degats)
        if self.endurance < 20:
            print(f"⚠️ {self.nom} est très fatigué ! Substitution suggérée.")

    def action_passer(self):
        """Action de passe influencée par la précision ."""
        # Logique de probabilité d'interception ici
        probabilite_reussite = self.calculer_competence(facteur_action=1.2) * 0.1
        return random.random() < probabilite_reussite

    def action_tirer(self):
        """Action de tir dépendant de précision et force ."""
        # Logique de probabilité de but modulée par la fatigue et la position
        probabilite_but = (self.calculer_competence(facteur_action=1.0) / 100.0)
        return random.random() < probabilite_but

    def __str__(self):
        """Méthode pour l'affichage des stats du joueur ."""
        statut = "Blessé" if self.est_blesse else "OK"
        return f"{self.nom} ({statut}) - F:{self.force}, P:{self.precision}, E:{self.endurance}, C:{self.confiance}"

# --- Classe Equipe ---
class Equipe:
    """
    Représente une équipe de football.
    Attributs : nom, liste de joueurs, stratégie.
    """
    def __init__(self, nom: str, joueurs: list[Joueur], formation: str = "4-4-2"):
        self.nom = nom
        self.joueurs_actifs = joueurs[:11] # Les 11 joueurs sur le terrain
        self.joueurs_reserve = joueurs[11:] # Les remplaçants
        self.score = 0
        # Paramètres d'équipe 
        self.formation = formation 
        self.niveau_collectif = 75 # Exemple
        self.priorite_attaque = 0.5 # 0.0 (Défense) à 1.0 (Attaque)

    def ajouter_but(self):
        """Met à jour le score ."""
        self.score += 1

    def selectionner_acteur(self) -> Joueur:
        """
        Sélectionne un joueur actif (selon la stratégie ou au hasard)
        pour effectuer une action .
        """
        # Pour l'exemple, sélection aléatoire d'un joueur actif
        return random.choice(self.joueurs_actifs)

    def effectuer_substitution(self, entrant: Joueur, sortant: Joueur):
        """Permet d'échanger un joueur sur le terrain avec un réserviste."""
        try:
            index = self.joueurs_actifs.index(sortant)
            self.joueurs_actifs[index] = entrant
            self.joueurs_reserve.append(sortant)
            self.joueurs_reserve.remove(entrant)
            print(f"🔄 Substitution pour {self.nom} : {entrant.nom} entre, {sortant.nom} sort.")
        except ValueError:
            print("Erreur: Le joueur à faire sortir n'est pas sur le terrain.")

    def __str__(self):
        return f"Équipe : {self.nom} (Score: {self.score})"

# --- Classe Match (Non implémentée ici mais nécessaire ) ---
# La classe Match orchestrerait le jeu et contiendrait la boucle principale.