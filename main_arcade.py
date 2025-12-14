import arcade
import game_of_life
import numpy as np

# Constantes
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 650
SCREEN_TITLE = "Jeu de la Vie - Arcade Edition 🚀"
CELL_SIZE = 15
MARGIN = 1 # Espace entre cellules
GRID_SIZE = 40 # N
UPDATE_RATE = 1.0 / 10.0 # 10 FPS

class GameOfLifeWindow(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        
        self.grid_size = GRID_SIZE
        self.matrice = game_of_life.creer_matrice(self.grid_size, 0.3)
        
        self.playing = False
        self.time_accumulated = 0.0
        
        # Background
        self.background_color = arcade.color.BLACK
        
        # SpriteList pour le rendu optimisé
        self.sprite_list = arcade.SpriteList()
        # On peut pré-créer les sprites si on veut, mais recréer la liste à chaque frame 
        # pour N=40 (1600 items) est acceptable en Python/Arcade moderne.
        # Pour une version plus performante, on mettrait à jour la texture/couleur.
        
    def on_draw(self):
        """Rendu de l'écran."""
        self.clear()
        
        # Calcul de la taille totale de panneau de jeu
        board_width = self.grid_size * (CELL_SIZE + MARGIN)
        
        # Centrer la grille horizontalement
        start_x = (SCREEN_WIDTH - board_width) // 2
        start_y = SCREEN_HEIGHT - 60 
        
        # Couleurs
        color_alive = arcade.color.NEON_GREEN
        color_white = arcade.color.WHITE
        
        rows, cols = np.where(self.matrice > 0)
        
        for r, c in zip(rows, cols):
            val = self.matrice[r, c]
            
            # Arcade (0,0) is bottom-left
            # We calculate Left and Bottom coordinates for draw_lbwh_rectangle_filled
            left = start_x + c * (CELL_SIZE + MARGIN)
            # Row 0 is at the top (start_y). So bottom is start_y - cell_size.
            # Grid moves DOWN as r increases.
            bottom = start_y - r * (CELL_SIZE + MARGIN) - CELL_SIZE
            
            color = color_alive
            if val > 5: color = color_white
            
            # Using specific function available in Arcade 3.x found via inspection
            arcade.draw_lbwh_rectangle_filled(left, bottom, CELL_SIZE, CELL_SIZE, color)
        
        # UI Text
        arcade.draw_text(f"Generation: ?", 10, 20, arcade.color.WHITE, 14)
        status = "PLAYING" if self.playing else "PAUSED"
        arcade.draw_text(f"Status: {status}", 150, 20, arcade.color.YELLOW, 14)
        arcade.draw_text("Space: Start/Stop | C: Clear | Click: Draw", 300, 20, arcade.color.GRAY, 12)

    def on_update(self, delta_time):
        """Logique de mise à jour."""
        if self.playing:
            self.time_accumulated += delta_time
            if self.time_accumulated > UPDATE_RATE:
                self.matrice = game_of_life.etat_suivant(self.matrice)
                self.time_accumulated = 0.0
    
    def on_mouse_press(self, x, y, button, modifiers):
        """Interaction Souris."""
        board_width = self.grid_size * (CELL_SIZE + MARGIN)
        start_x = (SCREEN_WIDTH - board_width) // 2
        start_y = SCREEN_HEIGHT - 60
        
        # Inversion logique coordonnees
        # pixel_x = start_x + c * size  => c = (pixel_x - start_x) / size
        # pixel_y_center = start_y - r * size - half_size
        # Mais pour la hit box globale:
        # Top grid edges = start_y
        
        if start_x <= x <= start_x + board_width:
             # Y est inversé
             dist_from_top = start_y - y
             if dist_from_top >= 0:
                 r = int(dist_from_top / (CELL_SIZE + MARGIN))
                 c = int((x - start_x) / (CELL_SIZE + MARGIN))
                 
                 if 0 <= c < self.grid_size and 0 <= r < self.grid_size:
                     if self.matrice[r, c] > 0:
                         self.matrice[r, c] = 0
                     else:
                         self.matrice[r, c] = 1

    def on_key_press(self, key, modifiers):
        if key == arcade.key.SPACE:
            self.playing = not self.playing
        elif key == arcade.key.C:
            self.matrice = np.zeros((self.grid_size, self.grid_size), dtype=int)

def main():
    window = GameOfLifeWindow(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
    arcade.run()

if __name__ == "__main__":
    main()
