import pygame

class Button:
    def __init__(self, x, y, width, height, text, font, base_color, hover_color, text_color):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.font = font
        self.base_color = base_color
        self.hover_color = hover_color
        self.text_color = text_color
        self.is_hovered = False
        
        # Style settings
        self.border_radius = 12
        self.shadow_offset = 3
        self.shadow_color = (0, 0, 0, 100) # Alpha not directly supported with rect, distinct color for shadow
        
    def check_hover(self, mouse_pos):
        """Met à jour l'état survolé."""
        self.is_hovered = self.rect.collidepoint(mouse_pos)
        
    def draw(self, screen):
        """Dessine le bouton avec style."""
        # Couleur actuelle
        color = self.hover_color if self.is_hovered else self.base_color
        
        # Ombre (simple décalage gris foncé)
        shadow_rect = self.rect.copy()
        shadow_rect.x += self.shadow_offset
        shadow_rect.y += self.shadow_offset
        # Pour l'ombre, on peut juste dessiner un rect noir/foncé
        # Si le fond est sombre, l'ombre doit être plus sombre ou ignorée.
        # Ici on fait une ombre générique sombre.
        pygame.draw.rect(screen, (30, 30, 30), shadow_rect, border_radius=self.border_radius)
        
        # Bouton principal
        pygame.draw.rect(screen, color, self.rect, border_radius=self.border_radius)
        
        # Texte centré
        text_surf = self.font.render(self.text, True, self.text_color)
        text_rect = text_surf.get_rect(center=self.rect.center)
        screen.blit(text_surf, text_rect)
        
    def is_clicked(self, event):
        """Retourne True si le bouton est cliqué."""
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.is_hovered:
                return True
        return False
