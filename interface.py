import pygame
import game_of_life
import storage
import numpy as np

def get_cell_from_mouse(mouse_pos, taille_cellule):
    x, y = mouse_pos
import ui_components # [NEW]

# Dimensions
taille_ecran = 800 # Original value
taille_cellule = 10 # Taille par défaut, sera recalculée

def get_cell_from_mouse(pos, cell_size): # Changed parameter names
    x, y = pos
    return x // cell_size, y // cell_size

def lancer_jeu(n=50, t=0.5):
    """
    Lance l'interface graphique du Jeu de la Vie.
    """
    # Dimensions de la grille
    # N is passed as argument
    
    global taille_cellule # Added global
    taille_cellule = max(1, int(taille_ecran / n)) # Recalculate based on n
    
    # Init matrix
    matrice = game_of_life.creer_matrice(n, t)
    
    # Initialisation de Pygame
    pygame.init()
    ecran = pygame.display.set_mode((taille_ecran + 140, taille_ecran))
    pygame.display.set_caption("Jeu de la Vie - Ultimate Edition")

    # Fonts: Use System Fonts to support Unicode icons (▶, 💾, etc.)
    # Try Segoe UI (Windows) first, then Arial, then default.
    try:
        font = pygame.font.SysFont("segoeui", 22)
        font_small = pygame.font.SysFont("segoeui", 18)
        font_icon = pygame.font.SysFont("segoeui", 26) 
    except:
        font = pygame.font.SysFont("arial", 22)
        font_small = pygame.font.SysFont("arial", 18)
        font_icon = pygame.font.SysFont("arial", 26)

    # Colors (used for button init)
    c_btn = (200, 200, 200)
    c_hover = (230, 230, 230)
    c_text = (30, 30, 30)

    # UI Panel Offset
    px = taille_ecran + 20
    
    # [NEW] Initialisation des Boutons Modernes
    btn_start = ui_components.Button(px, 30, 100, 40, "Start/Stop", font, c_btn, c_hover, c_text)
    btn_next = ui_components.Button(px, 80, 100, 40, "Next >", font, c_btn, c_hover, c_text)
    btn_clear = ui_components.Button(px, 130, 100, 40, "Clear 🗑", font, (200, 100, 100), (230, 120, 120), c_text) # Red-ish
    btn_save = ui_components.Button(px, 180, 100, 40, "Save 💾", font, c_btn, c_hover, c_text)
    btn_load = ui_components.Button(px, 230, 100, 40, "Load 📂", font, c_btn, c_hover, c_text)
    btn_grid = ui_components.Button(px, 300, 100, 40, "Grille #", font, c_btn, c_hover, c_text)
    
    btn_speed_down = ui_components.Button(px, 360, 40, 40, "-", font_icon, c_btn, c_hover, c_text)
    btn_speed_up = ui_components.Button(px + 60, 360, 40, 40, "+", font_icon, c_btn, c_hover, c_text)
    
    btn_theme = ui_components.Button(px, 420, 100, 40, "Theme 🎨", font, c_btn, c_hover, c_text)

    buttons = [btn_start, btn_next, btn_clear, btn_save, btn_load, btn_grid, btn_speed_down, btn_speed_up, btn_theme]

    # Themes
    THEMES = {
        "Classique": {
            "bg": (255, 255, 255), "grid": (220, 220, 220), 
            "cell": (0, 0, 0), "text": (0, 0, 0), "fade": False
        },
        "Dark": {
            "bg": (30, 30, 30), "grid": (50, 50, 50), 
            "cell": (255, 255, 255), "text": (255, 255, 255), "fade": False
        },
        "Matrix": {
            "bg": (0, 0, 0), "grid": (0, 50, 0), 
            "cell": (0, 255, 0), "text": (0, 255, 0), "fade": True
        },
        "Neon": {
            "bg": (10, 10, 20), "grid": (30, 0, 30), 
            "cell": (255, 0, 255), "text": (0, 255, 255), "fade": True
        }
    }
    current_theme_name = "Classique"
    theme_names = list(THEMES.keys())
    theme_idx = 0

    running = True
    pause = True
    generation = 0
    show_grid = False
    vitesse_delay = 100 # ms
    
    # Motifs
    MOTIFS = {
        "1": [(0,1), (1,2), (2,0), (2,1), (2,2)], # Glider
        "2": [(1,1), (1,2), (1,3), (2,2), (2,3), (2,4)], # Toad (approx)
        "3": [ # Gosper Glider Gun
             (5,1), (5,2), (6,1), (6,2),
             (3,13), (3,14), (4,12), (4,16), (5,11), (5,17), (6,11), (6,15), (6,17), (6,18), (7,11), (7,17), (8,12), (8,16), (9,13), (9,14),
             (1,25), (2,23), (2,25), (6,21), (6,22), (7,21), (7,22), (3,21), (3,22), (4,21), (4,22), (5,21), (5,22),
             (3,35), (3,36), (4,35), (4,36)
        ]
    }
    
    def placer_motif(matrice, motif_key, x, y):
        if motif_key not in MOTIFS: return
        points = MOTIFS[motif_key]
        n_dim = matrice.shape[0] # Changed n to n_dim
        for dx, dy in points:
            nx = (x + dx) % n_dim
            ny = (y + dy) % n_dim
            matrice[nx, ny] = 1

    while running:
        theme = THEMES[current_theme_name]
        
        # Mise à jour du style des boutons selon le thème (Text color mainly)
        if current_theme_name in ["Dark", "Matrix", "Neon"]:
            btn_base = (70, 70, 70)
            btn_hover = (100, 100, 100)
            btn_txt = (255, 255, 255)
        else:
            btn_base = (220, 220, 220)
            btn_hover = (240, 240, 240)
            btn_txt = (0, 0, 0)
            
        for b in buttons:
            if b != btn_clear: # Keep clear red
                b.base_color = btn_base
                b.hover_color = btn_hover
                b.text_color = btn_txt
        
        mouse_pos = pygame.mouse.get_pos() # Get mouse position once per frame
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            # Button Clicks
            if btn_start.is_clicked(event):
                pause = not pause
            elif btn_next.is_clicked(event):
                matrice = game_of_life.etat_suivant(matrice)
                generation += 1
            elif btn_clear.is_clicked(event):
                matrice = np.zeros((n, n), dtype=int)
                generation = 0
            elif btn_save.is_clicked(event):
                storage.sauvegarder_grille(matrice)
            elif btn_load.is_clicked(event):
                loaded = storage.charger_grille()
                if loaded is not None:
                    if loaded.shape == (n, n):
                        matrice = loaded
                        generation = 0 
                    else:
                        print(f"Attention: La grille chargée a une taille {loaded.shape} vs {n}x{n}")
            elif btn_grid.is_clicked(event):
                show_grid = not show_grid
            elif btn_speed_down.is_clicked(event):
                vitesse_delay = min(1000, vitesse_delay + 20)
            elif btn_speed_up.is_clicked(event):
                vitesse_delay = max(10, vitesse_delay - 20)
            elif btn_theme.is_clicked(event):
                theme_idx = (theme_idx + 1) % len(theme_names)
                current_theme_name = theme_names[theme_idx]

            # Keyboard & Mouse Drawing
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    pause = not pause
                elif event.key == pygame.K_1:
                    mx, my = mouse_pos
                    if mx < taille_ecran:
                        cx, cy = get_cell_from_mouse((mx, my), taille_cellule)
                        placer_motif(matrice, "1", cx, cy)
                elif event.key == pygame.K_2:
                    mx, my = mouse_pos
                    if mx < taille_ecran:
                        cx, cy = get_cell_from_mouse((mx, my), taille_cellule)
                        placer_motif(matrice, "2", cx, cy)
                elif event.key == pygame.K_3:
                    mx, my = mouse_pos
                    if mx < taille_ecran:
                        cx, cy = get_cell_from_mouse((mx, my), taille_cellule)
                        placer_motif(matrice, "3", cx, cy)
                
        # Hover update for buttons
        for b in buttons:
            b.check_hover(mouse_pos)
            
        # Interaction Mouse Draw
        if pygame.mouse.get_pressed()[0] or pygame.mouse.get_pressed()[2]: 
            mx, my = mouse_pos
            if mx < taille_ecran and my < taille_ecran:
                cx, cy = get_cell_from_mouse((mx, my), taille_cellule)
                if 0 <= cx < n and 0 <= cy < n:
                    if pygame.mouse.get_pressed()[0]:
                        matrice[cx, cy] = 1 # Draw
                    else:
                        matrice[cx, cy] = 0 # Erase

        if not pause:
            matrice = game_of_life.etat_suivant(matrice)
            generation += 1

        ecran.fill(theme["bg"])

        # Afficher la grille
        rows, cols = np.where(matrice > 0)
        
        for r, c in zip(rows, cols):
            val = matrice[r, c]
            color = theme["cell"]
            
            # Simple fade logic based on age
            if theme["fade"] and val > 1:
                if current_theme_name == "Matrix":
                    factor = max(0.2, 1.0 - (val * 0.05))
                    color = (0, int(255 * factor), 0)
                elif current_theme_name == "Neon":
                     green_val = min(255, (val * 10))
                     color = (255 - green_val//2, green_val, 255)

            x = r * taille_cellule
            y = c * taille_cellule
            rect = pygame.Rect(x, y, taille_cellule, taille_cellule)
            pygame.draw.rect(ecran, color, rect)
            
        # Afficher le quadrillage
        if show_grid:
            for i in range(n + 1):
                pygame.draw.line(ecran, theme["grid"], (i * taille_cellule, 0), (i * taille_cellule, taille_ecran))
                pygame.draw.line(ecran, theme["grid"], (0, i * taille_cellule), (taille_ecran, i * taille_cellule))

        # Dessiner les boutons
        for b in buttons:
            b.draw(ecran)
        
        # Affichage Stats
        txt_color = theme["text"]
        pop = game_of_life.compter_population(matrice)
        stats_y_start = 480 # Adjusted Y position
        
        stats_text = [
            f"Gen: {generation}",
            f"Pop: {pop}",
            f"Speed: {1000//vitesse_delay} fps", # Approx
            f"Theme: {current_theme_name}"
        ]
        
        for i, line in enumerate(stats_text):
            ecran.blit(font_small.render(line, True, txt_color), (taille_ecran + 10, stats_y_start + i * 20))

        # Shortcuts help (Condensed)
        help_y = 10 # Adjusted Y position
        ecran.blit(font_small.render("1,2,3: Motifs", True, txt_color), (taille_ecran + 10, help_y))
        
        pygame.display.flip()
        
        if not pause:
             pygame.time.delay(vitesse_delay)
        else:
             pygame.time.delay(50) 

    pygame.quit()
