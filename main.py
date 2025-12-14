import interface
import sys

def main():
    print("Lancement du Jeu de la Vie de Conway")
    print("Lancement du Jeu de la Vie de Conway (Edition NaimMG)")
    
    try:
        n = input("Entrez la taille de la grille (N) [défaut 50]: ")
        if not n.strip():
            n = 50
        else:
            n = int(n)
            
        t = input("Entrez le taux de remplissage (0.1 - 0.9) [défaut 0.5]: ")
        if not t.strip():
            t = 0.5
        else:
            t = float(t)
            if t > 1.0:
                 print(f"Attention: Taux {t} > 1. Ramené à 1.0")
                 t = 1.0
            elif t < 0.0:
                 print(f"Attention: Taux {t} < 0. Ramené à 0.0")
                 t = 0.0
            
    except ValueError:
        print("Valeur invalide. Utilisation des valeurs par défaut: N=50, T=0.5")
        n = 50
        t = 0.5

    interface.lancer_jeu(n, t)

if __name__ == "__main__":
    main()
