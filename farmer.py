import pygame
from tiles import *
from variables import *
from world import World
from player import Player
import math
import random

def create_farmer(world, display, player):
    """Crée un fermier sur une tuile au bord de la map"""
    random_border_tile_example = world.random_border_tile(world.border_tiles(world.tiles_list))
    farmer = Farmer(random_border_tile_example.x, random_border_tile_example.y, world, display, player)
    return farmer

def farmers_control(world, lvl, player, display):
    """Permet de controler l'apparition des fermiers, et de moduler leur nombre, ainsi que le moment ou ils apparraissent.
       On peut maintenant créer des vagues de fermiers en fonction du nombre de poussins"""
    if lvl == 1:

        if world.egg == 4:
            world.farmers.append(create_farmer(world, display, player))
    
    elif lvl == 2:
        
        if (player.piou_piou_number + player.big_piou_piou_number) in [0, 1, 2, 3]:
            if world.egg == 4:
                world.farmers.append(create_farmer(world, display, player))
        elif (player.piou_piou_number + player.big_piou_piou_number) > 3:
            if world.egg == 2:
                world.farmers.append(create_farmer(world, display, player))
            if world.egg == 4:
                world.farmers.append(create_farmer(world, display, player))

    else:
        if (player.piou_piou_number + player.big_piou_piou_number) in [0, 1, 2]:
            if world.egg == 4:
                world.farmers.append(create_farmer(world, display, player))
        elif (player.piou_piou_number + player.big_piou_piou_number) in [3, 4, 5]:
            if world.egg == 2:
                world.farmers.append(create_farmer(world, display, player))
            if world.egg == 4:
                world.farmers.append(create_farmer(world, display, player))
        elif (player.piou_piou_number + player.big_piou_piou_number) > 5:
            if world.egg == 2:
                world.farmers.append(create_farmer(world, display, player))
            if world.egg == 3:
                world.farmers.append(create_farmer(world, display, player))
            if world.egg == 6:
                world.farmers.append(create_farmer(world, display, player))



        
class Farmer:
    def __init__(self, x: int, y: int, world: World, display: pygame.display, player: Player):
        """Un fermier, avec ses coordonnées (x, y)"""
        self.display = display
        self.x: int = x
        self.y: int = y
        self.world: World = world
        self.neighbors_list: list = self.neighbors(self.x, self.y, self.world)
        self.origin: Tile = {"x": self.find_current_tile().x, "y": self.find_current_tile().y}
        self.destination: Tile = world.pos_list[0]
        self.goal_done: bool = self.is_at_nest()
        self.alive: bool = True
        self.tuile_traversees = 0
        self.player = player
        self.numero = len(world.farmers)
        self.color = FARMER_COLOR[self.numero % len(FARMER_COLOR)]
        self.fear_time = 0
        self.fear_limit = random.randint(1,7)

    def draw(self):
        """Affiche le fermier"""
        if self.alive :
            image = pygame.transform.scale(FARMER, (self.world.tile_width + 2 * GAP, self.world.tile_height + 2 * GAP))
            self.display.blit(image, (self.x - self.world.tile_width // 2, self.y - self.world.tile_height // 2))  
            self.tuile_traversees += 1

    def neighbors(self, x: int, y: int, world: World) -> list:
        """Prend la position d'une tuile ((x, y), qui n'est pas son centre), et renvoie la position des tuiles adjacentess dans une liste"""
        x_centre = x
        y_centre = y

        res = []

        top_tile = (x_centre, y_centre - world.gap - world.tile_height)
        bottom_tile = (x_centre, y_centre  + world.gap + world.tile_height)
        left_high_tile = (x_centre - world.gap - 3 * world.tile_width // 4, y_centre - world.gap // 2 - world.tile_height // 2)
        left_bottom_tile = (x_centre - world.gap - 3 * world.tile_width // 4, y_centre + world.gap // 2 + world.tile_height // 2)
        right_high_tile = (x_centre + world.gap + 3 * world.tile_width // 4, y_centre - world.gap // 2 - world.tile_height // 2)
        right_bottom_tile = (x_centre + world.gap + 3 * world.tile_width // 4, y_centre + world.gap // 2 + world.tile_height // 2)

        res.append(top_tile)
        res.append(bottom_tile)
        res.append(left_high_tile)
        res.append(left_bottom_tile)
        res.append(right_high_tile)
        res.append(right_bottom_tile)
        
        return res

    def find_current_tile(self):
        """Renvoie la tuile sur laquelle se trouve le fermier"""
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

    def is_at_nest(self) -> bool:
        """Renvoie True si le fermier est au nid False sinon. Met automatiquement a jour "self.goal_done" """
        res = False
        if self.find_current_tile() == self.world.tiles_list[0] and self.world.tiles_list[0].tiletype != "nest":
            res = True
            self.goal_done = True
            self.world.egg = 0
            self.world.tiles_list[0].tiletype = "nest"
            
            self.world.stolen_eggs += 1
            if self.world.stolen_eggs == 3:
                self.world.state = 6
        return res

    def is_at_origin(self) -> bool:
            """Renvoie True si le fermier est au nidn False sinon"""
            res = False
            if (self.find_current_tile()):
                if {"x": self.find_current_tile().x, "y":self.find_current_tile().y} == self.origin:
                    res = True
            else:
                self.alive = False
            return res

    def change_destination(self) -> None:
        """Change la tuile destination du fermier lorsqu'il touche le nid"""
        if self.is_at_nest() :
            self.destination = self.origin
        elif self.is_at_origin():
            self.destination = self.world.pos_list[0]
        elif self.world.egg == 0:
            self.destination = self.origin
            self.goal_done = True

        

    def way_to_follow(self) -> None:
        """Renvoie les coordonées par lesquelles va passer le fermier sous forme d'une liste"""
        return None

    def disappear(self) -> None:
        """Fais disparaitre le fermier si il a atteint le nid et si il est revenu à son point de départ"""
        if self.is_at_origin() and self.goal_done :
            self.alive = False
        return None

    def action(self) -> None:
        if self.alive:
            self.change_destination()
            if not self.collision():
                self.x, self.y = self.next_tuile()
            self.neighbors_list = self.neighbors(self.x, self.y, self.world)
            self.find_current_tile()
            self.disappear()

            if self.collision():
                self.destination = self.origin
                self.goal_done = True

            if self.is_surrounded():
                self.world.win = True
                self.world.state = 5

    def collision(self) -> bool:
        """Renvoie True si le fermier va se faire picorer les jambes, False sinon"""            
        if self.player.big_piou_piou_number == 0:
            return (self.player.x, self.player.y) in [(self.x, self.y), self.next_tuile()]
        else:
            return (self.x, self.y) in self.player.pos_history[-(self.player.big_piou_piou_number + 1):] or self.next_tuile() in self.player.pos_history[-(self.player.big_piou_piou_number + 1):]

    def closest_neighbor(self, x: int, y: int, destination: dict) -> tuple:
        """Renvoie la tuile voisine qui est la plus proche de la destination"""
        res = (x, y)
        distance_min = WINDOW_WIDTH ** 2 * 2

        for tuile in self.neighbors(x, y, self.world):
            nx, ny = tuile

            if self.tile_exists(nx, ny):
                dx = nx - destination["x"]
                dy = ny - destination["y"]
                distance = dx ** 2 + dy ** 2

                if distance_min > distance:
                    distance_min = distance
                    res = tuile

        return res

    def next_tuile(self) -> tuple:
        """Renvoie les coordonnées sur lesquelles le fermier doit aller pour se rapprocher le plus de sa destination, ou doit aller pour échapper au joueur"""
        distance = self.player_distance(self.player)

        if self.fear_time >= self.fear_limit:
            res = self.closest_neighbor(self.x, self.y, self.destination)
        else :
            if distance < 2 * self.world.tile_width:
                direction = self.direction_escape_player(self.player)
                tile = self.tile_for_direction(direction)
                res = tile
                self.fear_time += 1
                if not self.tile_exists(tile[0], tile[1]):
                    self.alive = False
            else:
                res = self.closest_neighbor(self.x, self.y, self.destination)

        return res
    
    def same_position(self, x: int, y: int, tile: dict) -> bool:
        """Renvoie True si la position (x, y) est sur la tuile en paramètre"""
        return 8 > abs(x - tile["x"]) and 8 > abs(y - tile["y"])

    def path_to(self, x: int, y: int, destination: dict) -> list :
        """Renvoie la liste des positions par lesquelles on passe pour aller de (x, y) à la destination"""
        path = []
        while not self.same_position(x, y, destination) and 100 > len(path):
            x, y = self.closest_neighbor(x, y, destination)
            path.append((x, y))
        return path

    def future_path(self) -> list:
        """Renvoie toutes les positions par lesquelles le fermier va passer"""
        if not self.alive:
            return []

        nest = self.world.pos_list[0]

        if self.goal_done:
            return self.path_to(self.x, self.y, self.origin)

        way = self.path_to(self.x, self.y, self.destination)
        if way:
            way.pop(-1)
        return way

        
    def draw_path(self):
        """Va afficher le chemin d'un fermier"""
        image = pygame.transform.scale(PATH_TILES[self.numero % len(PATH_TILES)], (self.world.tile_width, self.world.tile_height))
        for x, y in self.future_path():
            self.display.blit(image, (x - self.world.tile_width // 2, y - self.world.tile_height // 2))

    def player_distance(self, player):
        """Renvoie la distance entre le fermier et le joueur"""
        return math.sqrt((self.x - player.x)**2 + (self.y - player.y)**2)
    
    def direction_escape_player(self, player):
        """Renvoie la direction qu'il faut pour s'éloigner du fermier"""
        dist_x = self.x - player.x
        dist_y = self.y - player.y

        if dist_x < 0:
            x_direction = "left"
        elif 0 < dist_x :
            x_direction = "right"
        else:
            x_direction = None

        if dist_y < 0:
            y_direction = "top"
        elif 0 < dist_y :
            y_direction = "bottom"
        else:
            y_direction = None

        return (x_direction, y_direction)
    
    def tile_for_direction(self, direction):
        """Prend un tuple direction (x, y) pour échapper au joueur et va renvoyer la tuile correspondante à cette direction"""
        if direction == ("left", "top"):
            res = self.neighbors_list[2]

        elif direction == ("left", "bottom"):
            res = self.neighbors_list[3]

        elif direction == ("right", "top"):
            res = self.neighbors_list[4]

        elif direction == ("right", "bottom"):
            res = self.neighbors_list[5]

        elif direction == (None, "top"):
            res = self.neighbors_list[0]

        elif direction == (None, "bottom"):
            res = self.neighbors_list[1]

        elif direction == ("left", None):
            res = self.neighbors_list[2]

        elif direction == ("right", None):
            res = self.neighbors_list[4]

        else:
            #Pour éviter que le fermier fasse afficher des bugs inutilement
            res = (self.x, self.y) 

        return res

    def tile_exists(self, x, y):
        """Vérifie si une position est une tuile sur le jeu (pour palier au problème de find_current_tile)"""
        res = False
        for tile in self.world.pos_list:
            if abs(x - tile["x"]) < 8 and abs(y - tile["y"]) < 8:
                res = True
        return res


    def is_surrounded(self) -> bool:
        """Renvoie True si toutes les cases voisines sont occupées par de poussins costauds ou par la poule"""
        res = True
        n = self.neighbors_list

        for t in n:
            t = self.world.find_tile(t[0], t[1])
            if not t in self.player.pos_history[-(self.player.big_piou_piou_number + 1):]:
                res = False
                break
        return res
    