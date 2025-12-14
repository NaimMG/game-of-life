# Jeu de la Vie de Conway (Ultimate Edition) 🧬

Une implémentation Python moderne, modulaire et riche en fonctionnalités du célèbre automate cellulaire de John Conway.

![Banner](https://img.shields.io/badge/Python-3.12-blue) ![License](https://img.shields.io/badge/License-MIT-green)

## 🌟 Fonctionnalités

*   **Interface Moderne** : UI personnalisée avec boutons arrondis, effets de survol et icônes (via Pygame).
*   **Monde Torique** : L'univers est infini (les bords sont connectés comme dans Pac-Man).
*   **Thèmes Visuels** : 4 ambiances (Classique, Sombre, Matrix, Néon).
*   **Vieillissement** : Les cellules changent de couleur en fonction de leur âge.
*   **Intelligence Artificielle** : Un algorithme génétique capable d'évoluer des configurations initiales optimales.
*   **Outils d'Analyse** : Graphiques de performance et d'évolution de population.
*   **Mode Haute Performance** : Prototype expérimental utilisant l'accélération GPU via la librairie `arcade`.

## 📂 Structure du Code

Voici le détail de chaque fichier du projet pour vous aider à naviguer :

### 核心 Core (Le Moteur)
*   **`main.py`** : 
    *   📌 **Point d'entrée du programme.** Il demande à l'utilisateur la taille de la grille et lance l'interface graphique. C'est le chef d'orchestre.
*   **`game_of_life.py`** : 
    *   🧠 **Logique pure.** Contient les règles mathématiques du jeu (calcul des voisins via NumPy, mise à jour des cellules, gestion de l'âge). Il est indépendant de l'interface graphique.

### 🖥 Interface (Le Visuel)
*   **`interface.py`** : 
    *   🎨 **Affichage Principal.** Gère la fenêtre Pygame, la boucle de jeu, les événements souris/clavier et le dessin de la grille.
*   **`ui_components.py`** : 
    *   🛠 **Boîte à outils UI.** Définit la classe `Button` pour créer des interfaces modernes (boutons arrondis, ombres, survols) réutilisables.

### 🧠 Intelligence Artificielle & Analyse
*   **`genetic.py`** : 
    *   🧬 **Algorithme Génétique.** Un script autonome qui crée une population de grilles aléatoires et les fait évoluer sur plusieurs générations pour trouver celle qui survit le plus longtemps ("Fitness Function"). Génère `best_genome.csv`.
*   **`analysis.py`** : 
    *   📊 **Statistiques.** Permet de tracer des courbes de performance (FPS) et d'analyser l'évolution de la population dans le temps avec `matplotlib`.

### 💾 Utilitaires & Expérimental
*   **`storage.py`** : 
    *   💾 **Sauvegarde.** Gère l'écriture et la lecture des fichiers CSV (`sauvegarder_grille`, `charger_grille`) pour ne jamais perdre une partie.
*   **`main_arcade.py`** : 
    *   🚀 **Prototype GPU.** Une version alternative du moteur de rendu utilisant la librairie `arcade` au lieu de Pygame, pour tester des performances graphiques supérieures.

## 🚀 Installation

1.  **Cloner le dépôt** :
    ```bash
    git clone https://github.com/NaimMG/game-of-life.git
    cd game-of-life
    ```

2.  **Créer un environnement virtuel (recommandé)** :
    ```bash
    python -m venv venv
    # Windows
    .\venv\Scripts\activate
    # Mac/Linux
    source venv/bin/activate
    ```

3.  **Installer les dépendances** :
    ```bash
    pip install -r requirements.txt
    ```

## 🎮 Utilisation

### Lancer le jeu principal
```bash
python main.py
```
*   **Clic Gauche** : Donner la vie.
*   **Clic Droit** : Donner la mort.
*   **Touches 1, 2, 3** : Placer des motifs (Planeur, Crapaud, Canon).
*   **Espace** : Pause / A la main.

### Entraîner l'IA
```bash
python genetic.py
```
L'IA va simuler des générations pour trouver la grille la plus robuste. Le résultat est sauvegardé dans `best_genome.csv`. Chargez-le ensuite dans le jeu principal.

## 👥 Auteurs

Projet développé par **[NaimMG](https://github.com/NaimMG)**.
