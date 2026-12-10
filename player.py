import pygame
from tiles import *
from variables import *
from world import World


class Player:
    def __init__(self, x: int, y: int, world: World, display: pygame.display):
        """Un joueur, avec ses coordonnées (x, y)"""
        self.display = display
        self.x: int = x
        self.y: int = y
        self.picture =  PLAYER_RU
        self.world: World = world
        self.next_move = "up"
        self.moving = True
        self.actions_till_next_farmer = 10
        self.last_tile = self.find_current_tile()
        self.pos_history = [(self.x, self.y)]
        self.piou_piou_number = 0
        self.big_piou_piou_number = 0
        self.moves = []
        self.fake_move_number_in_a_row = 0

    def draw(self):
        """Affiche le joueur"""
        image = pygame.transform.scale(self.picture, (self.world.tile_width, self.world.tile_height))
        self.display.blit(image, (self.x - self.world.tile_width // 2, self.y - self.world.tile_height // 2))  #la valeur ici est arbitraire mais marche. elle est la pour centrer l'affichage du joueur sur une tuile, a changer dans le futur
        # On dessine tous les poussins
        for i in range(2, self.big_piou_piou_number + 2):
            bigpioumage = pygame.transform.scale(PIOU_PIOU_COSTAUD, (self.world.tile_width, self.world.tile_height))
            self.display.blit(bigpioumage, (self.pos_history[-i][0] - self.world.tile_width // 2, self.pos_history[-i][1] - self.world.tile_height // 2))
        for i in range(self.big_piou_piou_number + 2, self.piou_piou_number + 2):
            pioumage = pygame.transform.scale(PIOU_PIOU, (self.world.tile_width, self.world.tile_height))
            self.display.blit(pioumage, (self.pos_history[-i][0] - self.world.tile_width // 2, self.pos_history[-i][1] - self.world.tile_height // 2))
        
    
    def move(self, direction: str):
        """Modifie les coordonnées x et y du joueur en fonction de la direction donnée"""
        really_move = True

        current_tile = self.find_current_tile()
        nest_x = self.world.tiles_list[0].x
        nest_y = self.world.tiles_list[0].y

        if direction == "up":
            if self.y - self.world.gap - self.world.tile_height >= self.world.top_border and (not abs(self.y - self.world.gap - self.world.tile_height - nest_y) < 6 or not (self.x == nest_x)):   # Il faut que ça soit supérieur parce que les coos descendent 
                self.y -= self.world.gap + self.world.tile_height
                tile = self.find_current_tile()
                self.x = tile.x
                self.y = tile.y
                # Si un poussin est déjà là
                if self.piou_piou_number > 1:
                    if (self.x, self.y) in self.pos_history[-self.piou_piou_number:]:
                        really_move = False
                        self.y += self.world.gap + self.world.tile_height

                self.next_move = "up"
                if self.picture == PLAYER_LD:
                    self.picture = PLAYER_LU
                elif self.picture == PLAYER_RD:
                    self.picture = PLAYER_RU
            else:
                really_move = False

        elif direction == "down":
            if self.y + self.world.gap + self.world.tile_height <= self.world.bottom_border and (not abs(self.y + self.world.gap + self.world.tile_height - nest_y) < 6 or not (self.x == nest_x)):    # Inversement ici
                self.y += self.world.gap + self.world.tile_height
                tile = self.find_current_tile()
                self.x = tile.x
                self.y = tile.y
                # Si un poussin est déjà là
                if self.piou_piou_number > 1:
                    if (self.x, self.y) in self.pos_history[-self.piou_piou_number:]:
                        really_move = False
                        self.y -= self.world.gap + self.world.tile_height
                
                self.next_move = "down"
                if self.picture == PLAYER_LU:
                    self.picture = PLAYER_LD
                elif self.picture == PLAYER_RU:
                    self.picture = PLAYER_RD
            else:
                really_move = False

        elif direction == "left":
            if self.x - self.world.gap - 3 * self.world.tile_width // 4 >= self.world.left_border and (((self.next_move == "up" and not abs(self.y - self.world.gap // 2 - self.world.tile_height // 2 - nest_y) < 6) or (self.next_move == "down" and not abs(self.y + self.world.gap // 2 + self.world.tile_height // 2 - nest_y) < 6) ) or not abs(self.x - self.world.gap - 3 * self.world.tile_width // 4 - nest_x) < 6):
                if self.next_move == "up":
                    if self.y - self.world.gap // 2 - self.world.tile_height // 2 >= self.world.top_border:
                        self.x -= self.world.gap + 3 * self.world.tile_width // 4
                        self.y -= self.world.gap // 2 + self.world.tile_height // 2
                        tile = self.find_current_tile()
                        self.x = tile.x
                        self.y = tile.y
                        # Si un poussin est déjà là
                        if self.piou_piou_number > 1:
                            if (self.x, self.y) in self.pos_history[-self.piou_piou_number:]:
                                really_move = False
                                self.x += self.world.gap + 3 * self.world.tile_width // 4
                                self.y += self.world.gap // 2 + self.world.tile_height // 2
                        
                        self.next_move = "down"
                        self.picture = PLAYER_LD
                        
                    else:
                        self.next_move = "down"
                        self.move("left")
                        really_move = False

                elif self.next_move == "down":
                    if self.y + self.world.gap // 2 + self.world.tile_height // 2 <= self.world.bottom_border:
                        self.x -= self.world.gap + 3 * self.world.tile_width // 4
                        self.y += self.world.gap // 2 + self.world.tile_height // 2
                        tile = self.find_current_tile()
                        self.x = tile.x
                        self.y = tile.y
                        # Si un poussin est déjà là
                        if self.piou_piou_number > 1:
                            if (self.x, self.y) in self.pos_history[-self.piou_piou_number:]:
                                really_move = False
                                self.x += self.world.gap + 3 * self.world.tile_width // 4
                                self.y -= self.world.gap // 2 + self.world.tile_height // 2

                        self.next_move = "up"
                        self.picture = PLAYER_LU
                        
                    else:
                        self.next_move = "up"
                        self.move("left")
                        really_move = False
            else:
                really_move = False

        elif direction == "right":
            if self.x + self.world.gap + 3 * self.world.tile_width // 4 <= self.world.right_border and (((self.next_move == "up" and not abs(self.y - self.world.gap // 2 - self.world.tile_height // 2 - nest_y) < 6) or (self.next_move == "down" and not abs(self.y + self.world.gap // 2 + self.world.tile_height // 2 - nest_y) < 6) ) or not abs(self.x + self.world.gap + 3 * self.world.tile_width // 4 - nest_x) < 6):
                if self.next_move == "up":
                    if self.y - self.world.gap // 2 - self.world.tile_height // 2 >= self.world.top_border:
                        self.x += self.world.gap + 3 * self.world.tile_width // 4
                        self.y -= self.world.gap // 2 + self.world.tile_height // 2
                        tile = self.find_current_tile()
                        self.x = tile.x
                        self.y = tile.y
                        # Si un poussin est déjà là
                        if self.piou_piou_number > 1:
                            if (self.x, self.y) in self.pos_history[-self.piou_piou_number:]:
                                really_move = False
                                self.x -= self.world.gap + 3 * self.world.tile_width // 4
                                self.y += self.world.gap // 2 + self.world.tile_height // 2

                        self.next_move = "down"
                        self.picture = PLAYER_RD
                        
                    else:
                        self.next_move = "down"
                        self.move("right")
                        really_move = False

                elif self.next_move == "down":
                    if self.y + self.world.gap // 2 + self.world.tile_height // 2 <= self.world.bottom_border:
                        self.x += self.world.gap + 3 * self.world.tile_width // 4
                        self.y += self.world.gap // 2 + self.world.tile_height // 2
                        tile = self.find_current_tile()
                        self.x = tile.x
                        self.y = tile.y
                        # Si au moins deux poussins sont là
                        if self.piou_piou_number > 1:
                            if (self.x, self.y) in self.pos_history[-self.piou_piou_number:]:
                                really_move = False
                                self.x -= self.world.gap + 3 * self.world.tile_width // 4
                                self.y -= self.world.gap // 2 + self.world.tile_height // 2

                        self.next_move = "up"
                        self.picture = PLAYER_RU
                        
                    else:
                        self.next_move = "up"
                        self.move("right")
                        really_move = False
            else:
                really_move = False
        
        if really_move:
            tile = self.find_current_tile()
            self.x = tile.x
            self.y = tile.y
            self.handle_egg()
            self.pos_history.append((self.x, self.y))
            self.world.farmers_have_to_move = True
            self.fake_move_number_in_a_row = 0
        
        else:
            self.fake_move_number_in_a_row += 1

        self.moves.append((direction, self.next_move))


    def find_current_tile(self):
        """Renvoie la tuile sur laquelle se trouve le joueur"""
        found = False
        i = 0
        while not found and i < len(self.world.pos_list):
            if self.x - 8 < self.world.pos_list[i]["x"] < self.x + 8 and self.y - 8 < self.world.pos_list[i]["y"] < self.y + 8 :
                found = True
            else:
                i += 1

        if found:
            return self.world.tiles_list[i]
        else:
            print("Aucune tuile trouvée")

    
    def action(self):
        """L'action de ce tour"""
        tile = self.find_current_tile()
        if (tile.x, tile.y) != (self.last_tile.x, self.last_tile.y):
            # Spawn des poussins costauds si cheat mode actif
            if MODE_CHEAT and self.piou_piou_number < 6:
                self.piou_piou_number += 1
                self.big_piou_piou_number += 1

            if tile.tiletype == "seed":
                self.moving = False
                self.seed()
                tile.tiletype = "green"
                self.world.spawn_new_seed()

            self.actions_till_next_farmer -= 1
            self.last_tile = tile
            self.moving = True

        if self.is_stuck():
            self.world.state = 6

    
    def seed(self):
        if self.world.egg == 0:
            self.world.egg = 1
            self.world.tiles_list[0].tiletype = "egg1"
            self.world.have_egg = True
        else:
            if self.big_piou_piou_number < self.piou_piou_number:
                self.big_piou_piou_number += 1


    def handle_egg(self):
        """Gère l'oeuf"""
        if self.world.egg == 4:
            self.world.tiles_list[0].type = "egg2"
            self.world.tiles_list[0].tiletype = "egg2"

        elif self.world.egg == 8:
            self.world.tiles_list[0].type = "egg3"
            self.world.tiles_list[0].tiletype = "egg3"

        elif self.world.egg == 12:
            self.world.tiles_list[0].type = "egg4"
            self.world.tiles_list[0].tiletype = "egg4"

        elif self.world.egg == 16:
            self.world.tiles_list[0].type = "egg5"
            self.world.tiles_list[0].tiletype = "egg5"
        
        if self.world.egg == 20:
            self.world.egg = 0
            self.world.have_egg = False
            self.world.tiles_list[0].tiletype = "nest"
            self.piou_piou_number += 1
        elif self.world.egg != 0:
            self.world.egg += 1


    def is_stuck(self):
        """Renvoie True si le joueur a testé tous les mouvements possibles sans parvenir à bouger"""
        count = 0
        if self.fake_move_number_in_a_row > 0:
            for m in [("up", "up"), ("down", "down"), ("left", "up"), ("left", "down"), ("right", "up"), ("right", "down")]:
                if m in self.moves[- self.fake_move_number_in_a_row :]:
                    count += 1

        return count == 6
        

