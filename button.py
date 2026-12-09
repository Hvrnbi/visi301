import pygame
from tiles import *
from variables import *
from world import World

class Button:
    def __init__(self, size_x: int, size_y: int, x: int, y: int, text: str, display: pygame.display, world: World):
        """Un bouton qui contient une taille et des coordonnées ainsi que le texte qu'il contient."""
        self.size_x = size_x
        self.size_y = size_y
        self.x = x
        self.y = y
        self.rect = pygame.Rect(x, y, size_x, size_y)
        self.color = (255,  255, 255)
        self.text = text
        self.font = pygame.font.Font(None, 40)
        self.display = display
        self.world = world


    def draw(self, display):
        """Affiche le fermier"""
        pygame.draw.rect(display, self.color, self.rect, border_radius=10)
        text_surface = self.font.render(self.text, True, (0, 0, 0))
        text_rect = text_surface.get_rect(center=self.rect.center)
        display.blit(text_surface, text_rect)

    def clicked(self, event, lvl: int):
        """Permet de savoir si on a cliqué sur le bouton et passe en mode jeu"""
        if event.type == pygame.MOUSEBUTTONDOWN:
            pos_mouse = event.pos
            if self.x <= pos_mouse[0] <= (self.x + self.size_x) and  self.y <= pos_mouse[1] <= (self.y + self.size_y):
                self.world.state = lvl

