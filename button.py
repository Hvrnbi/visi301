import pygame
from tiles import *
from variables import *
from world import World

class Button:
    def __init__(self, size_x: int, size_y: int, x: int, y: int, text: str, state: int,display: pygame.display, world: World):
        """Un bouton qui contient une taille et des coordonnées ainsi que le texte qu'il contient."""
        self.size_x = size_x
        self.size_y = size_y
        self.x = x
        self.y = y
        self.state = state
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

    def clicked(self, event):
        """Permet de savoir si on a cliqué sur le bouton et passe en mode jeu"""
        if event.type == pygame.MOUSEBUTTONDOWN:
            pos_mouse = event.pos
            if self.x <= pos_mouse[0] <= (self.x + self.size_x) and  self.y <= pos_mouse[1] <= (self.y + self.size_y):
                self.world.state = self.state
                if self.world.state == 1:
                    self.world.tiles_list = self.world.create_tiles(1)
                elif self.world.state == 2:
                    self.world.tiles_list = self.world.create_tiles(2)
                elif self.world.state == 3:
                    self.world.tiles_list = self.world.create_tiles(3)

    def is_clicked(self, event):
        """Renvoie un booléen si le bouton a été cliqué"""
        res = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            pos_mouse = event.pos
            if self.x <= pos_mouse[0] <= (self.x + self.size_x) and  self.y <= pos_mouse[1] <= (self.y + self.size_y):
                res = True
        return res

    def hover(self):
        """Change la couleur du bouton si on passe dessus"""
        pos_mouse = pygame.mouse.get_pos()
        if self.x <= pos_mouse[0] <= (self.x + self.size_x) and  self.y <= pos_mouse[1] <= (self.y + self.size_y):
            self.color = (255,  255, 0)
        else:
            self.color = (255, 255, 255)