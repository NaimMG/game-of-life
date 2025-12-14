import unittest
import numpy as np
import game_of_life

class TestGameOfLife(unittest.TestCase):
    def test_creation_matrice(self):
        n = 10
        matrice = game_of_life.creer_matrice(n, 0.5)
        self.assertEqual(matrice.shape, (n, n))
        self.assertTrue(np.max(matrice) <= 1)
        self.assertTrue(np.min(matrice) >= 0)

    def test_regle_mort_isolement(self):
        # Cellule seule meurt (1 voisin < 2)
        matrice = np.zeros((3, 3), dtype=int)
        matrice[1, 1] = 1 # Center live
        matrice[0, 0] = 1 # One neighbor
        res = game_of_life.etat_suivant(matrice)
        self.assertEqual(res[1, 1], 0)

    def test_regle_survie(self):
        # 2 ou 3 voisins => survie
        matrice = np.zeros((3, 3), dtype=int)
        matrice[1, 1] = 1
        matrice[0, 0] = 1
        matrice[0, 1] = 1
        # Center has 2 neighbors
        res = game_of_life.etat_suivant(matrice)
        self.assertEqual(res[1, 1], 1)

    def test_regle_naissance(self):
        # 3 voisins => naissance
        matrice = np.zeros((3, 3), dtype=int)
        matrice[0, 0] = 1
        matrice[0, 1] = 1
        matrice[1, 0] = 1
        # Center (1,1) is dead and has 3 neighbors
        res = game_of_life.etat_suivant(matrice)
        self.assertEqual(res[1, 1], 1)

if __name__ == '__main__':
    unittest.main()
