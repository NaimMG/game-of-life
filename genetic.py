import numpy as np
import random
import game_of_life
import storage
import time

# --- Paramètres de l'IA ---
POPULATION_SIZE = 50   # Nombre de grilles candidates par génération (augmenter pour plus de diversité)
GENERATIONS = 20       # Nombre d'époques d'évolution
SIMULATION_STEPS = 50  # Nombre de tours du jeu pour évaluer une grille
MUTATION_RATE = 0.05   # Probabilité de mutation d'un gène
GRID_SIZE = 30         # Taille de la grille pour l'entraînement (plus petit = plus rapide)

def init_population(size, n):
    """Crée une population initiale de grilles aléatoires."""
    population = []
    for _ in range(size):
        # Taux aléatoire entre 0.1 et 0.5 pour ne pas saturer
        taux = random.uniform(0.1, 0.5)
        # On utilise game_of_life.creer_matrice mais on s'assure d'avoir des 0/1
        grid = game_of_life.creer_matrice(n, taux)
        # Remettre à 1 ou 0 strict (pas d'age initial)
        grid[grid > 0] = 1
        population.append(grid)
    return population

def fitness(grid):
    """
    Fonction d'évaluation (Fitness Function).
    Critère : Population finale après X étapes + Bonus si stable (pas morte).
    """
    simulation = np.copy(grid)
    history = []
    
    for _ in range(SIMULATION_STEPS):
        simulation = game_of_life.etat_suivant(simulation)
        pop = np.sum(simulation > 0)
        history.append(pop)
        if pop == 0: break # Morte prématurément
        
    final_pop = history[-1] if history else 0
    avg_pop = sum(history) / len(history) if history else 0
    
    # Score = Mix de population finale et moyenne (pour encourager la stabilité)
    score = final_pop + avg_pop * 0.5
    return score

def select_best(population, scores, top_n):
    """Sélectionne les meilleures grilles."""
    # Trie les indices par score décroissant
    sorted_indices = np.argsort(scores)[::-1]
    best_indices = sorted_indices[:top_n]
    return [population[i] for i in best_indices]

def crossover(parent1, parent2):
    """Croisement (Crossover) : Mélange deux grilles parentes."""
    n = parent1.shape[0]
    child = np.copy(parent1)
    # Coupe horizontale aléatoire
    cut = random.randint(0, n-1)
    # Le fils prend la partie basse du parent 2
    child[cut:, :] = parent2[cut:, :]
    return child

def mutate(grid):
    """Mutation : Inverse aléatoirement quelques cellules."""
    n = grid.shape[0]
    mutation_mask = np.random.rand(n, n) < MUTATION_RATE
    # XOR flip: 0->1, 1->0
    grid[mutation_mask] = 1 - grid[mutation_mask]
    return grid

def run_genetic_algorithm():
    print(f"🧬 Lancement de l'Algorithme Génétique ({GENERATIONS} générations)...")
    n = GRID_SIZE
    population = init_population(POPULATION_SIZE, n)
    
    best_overall_grid = None
    best_overall_score = -1
    
    start_time = time.time()

    for gen in range(GENERATIONS):
        scores = []
        # Evaluation
        for ind, grid in enumerate(population):
            score = fitness(grid)
            scores.append(score)
            
            if score > best_overall_score:
                best_overall_score = score
                best_overall_grid = np.copy(grid)
                
        avg_score = sum(scores) / len(scores)
        print(f"Génération {gen+1}/{GENERATIONS} - Score Max: {max(scores):.1f} - Score Moyen: {avg_score:.1f}")
        
        # Selection
        survivors = select_best(population, scores, top_n=int(POPULATION_SIZE * 0.2)) # Top 20%
        
        # Reproduction
        new_population = []
        # Elitisme: On garde les survivants tels quels
        new_population.extend([np.copy(s) for s in survivors])
        
        # On remplit le reste par croisement/mutation
        while len(new_population) < POPULATION_SIZE:
            p1 = random.choice(survivors)
            p2 = random.choice(survivors)
            child = crossover(p1, p2)
            child = mutate(child)
            new_population.append(child)
            
        population = new_population

    end_time = time.time()
    print(f"\n✅ Terminé en {end_time - start_time:.2f}s!")
    print(f"🏆 Meilleur score final : {best_overall_score:.1f}")
    
    # Sauvegarde
    filename = "best_genome.csv"
    storage.sauvegarder_grille(best_overall_grid, filename)
    print(f"💾 La Meilleure Grille a été sauvegardée sous '{filename}'.")
    print("👉 Lancez le jeu (main.py) et cliquez sur 'Load' (assurez-vous d'avoir N=30 ou redimensionnez la fenêtre) pour la voir !")
    
    return best_overall_grid

if __name__ == "__main__":
    run_genetic_algorithm()
