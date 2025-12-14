# Jeu de la Vie de Conway (Ultimate Edition) 🧬

Une implémentation Python moderne, modulaire et riche en fonctionnalités du célèbre automate cellulaire de John Conway.

![Banner](https://img.shields.io/badge/Python-3.12-blue) ![License](https://img.shields.io/badge/License-MIT-green)

## 🌟 Fonctionnalités

*   **Interface Moderne** : UI personnalisée avec boutons arrondis, effets de survol et icônes (via Pygame).
*   **Monde Torique** : L'univers est infini (les bords sont connectés comme dans Pac-Man).
*   **Thèmes Visuels** : 4 ambiances (Classique, Sombre, Matrix, Néon).
*   **Vieillissement** : Les cellules changent de couleur en fonction de leur âge.
*   **Intelligence Artificielle** : Un algorithme génétique (`genetic.py`) capable d'évoluer des configurations initiales optimales.
*   **Outils d'Analyse** : Graphiques de performance et d'évolution de population.
*   **Mode Haute Performance** : Prototype expérimental utilisant l'accélération GPU via la librairie `arcade`.

## 👥 Auteurs

Projet développé par **[NaimMG](https://github.com/NaimMG)**.

## 🚀 Installation

1.  **Cloner le dépôt** :
    ```bash
    git clone https://github.com/NaimMG/Projet-Jeu-De-La-Vie.git
    cd Projet-Jeu-De-La-Vie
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
