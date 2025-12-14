import numpy as np
import random

def creer_matrice(n, taux):
    """
    Crée une matrice NxN remplie aléatoirement de 0 et de 1 selon le taux t.
    :param n: Taille de la matrice (N x N)
    :param taux: Probabilité qu'une cellule soit vivante (entre 0.0 et 1.0)
    :return: Matrice numpy
    """
    # Create empty matrix
    matrice = np.zeros((n, n), dtype=int)
    
    # Calculate number of cells to fill
    nb_cellules = int(n * n * taux)
    
    # Get all possible coordinates
    indices = [(i, j) for i in range(n) for j in range(n)]
    
    # Randomly select positions
    # Note: random.sample is cleaner than the list append loop in original code
    positions_vivantes = random.sample(indices, nb_cellules)
    
    for i, j in positions_vivantes:
        matrice[i, j] = 1
        
    return matrice

def etat_suivant(matrice):
    """
    Calcule l'état suivant de la grille selon les règles du Jeu de la Vie.
    Mode Torique (Pac-Man) activé par défaut via np.roll.
    :param matrice: Matrice actuelle
    :return: Nouvelle matrice à l'étape t+1
    """
    # Masque des cellules vivantes
    alive_mask = matrice > 0
    alive_int = alive_mask.astype(int)
    
    # Calcul vectorisé des voisins avec wrapping (Torique)
    # np.roll shift elements circularly
    neighbors = (
        np.roll(alive_int, 1, axis=0) +   # Bas
        np.roll(alive_int, -1, axis=0) +  # Haut
        np.roll(alive_int, 1, axis=1) +   # Droite
        np.roll(alive_int, -1, axis=1) +  # Gauche
        np.roll(np.roll(alive_int, 1, axis=0), 1, axis=1) +   # Bas-Droite
        np.roll(np.roll(alive_int, 1, axis=0), -1, axis=1) +  # Bas-Gauche
        np.roll(np.roll(alive_int, -1, axis=0), 1, axis=1) +  # Haut-Droite
        np.roll(np.roll(alive_int, -1, axis=0), -1, axis=1)   # Haut-Gauche
    )
    
    nouvelle_matrice = np.zeros_like(matrice)
    
    # Règle 1: Survie (2 ou 3 voisins) -> Age augmente
    survivors = alive_mask & ((neighbors == 2) | (neighbors == 3))
    nouvelle_matrice[survivors] = matrice[survivors] + 1
    
    # Règle 2: Naissance (3 voisins exactement) -> Age 1
    born = (~alive_mask) & (neighbors == 3)
    nouvelle_matrice[born] = 1
                    
    return nouvelle_matrice

def compter_population(matrice):
    """
    Compte le nombre de cellules vivantes.
    """
    return np.sum(matrice > 0)
