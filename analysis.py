import time
import matplotlib.pyplot as plt
import game_of_life
import numpy as np

def chrono(m, n):
    """
    Mesure le temps moyen pour 1000 itérations.
    """
    start = time.time()
    for _ in range(100): # Reduced from 1000 to 100 for speed in demo, restore if needed
        game_of_life.etat_suivant(m)
    end = time.time()
    return (end - start) / 100

def analyser_performances():
    """
    Génère un graphique des performances en fonction de la taille de la matrice.
    """
    print("Analyse des performances en cours... (Cela peut prendre un peu de temps)")
    tailles = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
    temps = []
    
    t = 0.5
    for n in tailles:
        matrice = game_of_life.creer_matrice(n, t)
        temps_moyen = chrono(matrice, n)
        temps.append(temps_moyen)
        print(f"Taille {n}x{n}: {temps_moyen:.6f} s/iter")
        
    plt.plot(tailles, temps, "b-o")
    plt.xlabel('Taille de la matrice (N)')
    plt.ylabel('Temps de calcul moyen (s)')
    plt.title('Performance du Jeu de la Vie')
    plt.grid(True)
    plt.show()

def analyser_evolution_population():
    """
    Génère un graphique de l'évolution de la population pour différents taux de remplissage.
    """
    print("Analyse de l'évolution de la population... (N=50, 100 générations)")
    n = 50
    generations = 100
    taux_liste = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]
    colors = ['b', 'g', 'r', 'c', 'm', 'y', 'k', 'orange', 'purple']
    
    plt.figure(figsize=(10, 6))
    
    for idx, t in enumerate(taux_liste):
        print(f"Simulation taux {t}...")
        matrice = game_of_life.creer_matrice(n, t)
        pop_history = []
        
        for _ in range(generations):
            pop = game_of_life.compter_population(matrice)
            pop_history.append(pop)
            matrice = game_of_life.etat_suivant(matrice)
            
        plt.plot(range(generations), pop_history, color=colors[idx], label=f"Taux {t}")

    plt.xlabel('Génération')
    plt.ylabel('Nombre de cellules vivantes')
    plt.title('Évolution de la population selon le taux de remplissage initial')
    plt.legend()
    plt.grid(True)
    plt.show()

if __name__ == "__main__":
    print("1. Analyser les performances (Temps vs Taille)")
    print("2. Analyser l'évolution de la population (Pop vs Temps)")
    choix = input("Votre choix (1 ou 2) [défaut 1]: ")
    
    if choix == "2":
        analyser_evolution_population()
    else:
        analyser_performances()
