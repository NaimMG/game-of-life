import csv
import numpy as np

def sauvegarder_grille(matrice, nom_fichier='sauvegarde.csv'):
    """
    Sauvegarde la grille dans un fichier CSV.
    :param matrice: Matrice numpy
    :param nom_fichier: Chemin du fichier
    """
    try:
        with open(nom_fichier, 'w', newline='') as csvfile:
            writer = csv.writer(csvfile)
            for ligne in matrice:
                writer.writerow(ligne)
        print(f"Grille sauvegardée dans {nom_fichier}")
    except Exception as e:
        print(f"Erreur lors de la sauvegarde : {e}")

def charger_grille(nom_fichier='sauvegarde.csv'):
    """
    Charge une grille depuis un fichier CSV.
    :param nom_fichier: Chemin du fichier
    :return: Matrice numpy ou None si erreur
    """
    try:
        with open(nom_fichier, 'r') as csvfile:
            reader = csv.reader(csvfile)
            matrice = [list(map(float, ligne)) for ligne in reader]
        return np.array(matrice, dtype=int)
    except FileNotFoundError:
        print(f"Fichier {nom_fichier} introuvable.")
        return None
    except Exception as e:
        print(f"Erreur lors du chargement : {e}")
        return None
