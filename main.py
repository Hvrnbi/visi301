import pygame, sys
from pygame.locals import * # Import des constantes de pygame
from world import World
from variables import *
from player import *
from farmer import *
from button import *



# Fonctions

def main():
    """La fonction pricipale"""

    ### Menu du jeu


    ### Initialmisation ###
    pygame.init()   # La fonction secrète, on sait pas ce qu'elle fait mais elle doit être là

    display = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT)) # Taille de la fenêtre

    pygame.display.set_caption("VISI301")   # Nom de la fenêtre, à changer à la fin TODO

    # Création du monde
    world = World(display, NB_COL, NB_ROW, GAP)

    ### Création du menu

    font = pygame.font.Font(None, 80)
    titre = font.render("The Chick Parade", True, (255,  255, 255))
    titre_rectangle = titre.get_rect()
    titre_rectangle.center = (WINDOW_WIDTH//2, WINDOW_HEIGHT//4)

    play_button = Button(WINDOW_WIDTH//7, WINDOW_HEIGHT//12, WINDOW_WIDTH//2 - (WINDOW_WIDTH//14), WINDOW_HEIGHT//2 - (WINDOW_HEIGHT//24), "Jouer", display, world)           #WINDOW_WIDTH = 1920 WINDOW_HEIGHT = 1080
    # Horloge du jeu
    clock = pygame.time.Clock()

    player = Player(world.pos_list[1]["x"], world.pos_list[1]["y"], world, display) # On initialise le joueur sur la première tuile en dessous du nid

    compteur = 0        # initialisation d'un compteur de situation d'entrainement pour l'IA

    ### Boucle principale ###
    while True:

        # On gère les évènements
        for event in pygame.event.get():

            if world.state == "menu":
                play_button.clicked(event)

            elif world.state == "jeu":

                # On gère les touches
                if event.type == pygame.KEYDOWN:

                    if event.key == pygame.K_z:
                        if player.moving:
                            player.move("up")

                    elif event.key == pygame.K_s:
                        if player.moving:
                            player.move("down")

                    elif event.key == pygame.K_q:
                        if player.moving:
                            player.move("left")

                    elif event.key == pygame.K_d:
                        if player.moving:
                            player.move("right")

                    
                    # On gère la création et les actions des fermiers
                    farmers_control(world, player, display)

                    for farmer in world.farmers:
                        farmer.action()

            # Fermeture du jeup
            if event.type == QUIT:
                pygame.quit()

                sys.exit()

        # À chaque tick on fait ce qu'il y a là
        display.fill(BACKGROUND_COLOR)
        if world.state == "menu":
            image = pygame.transform.scale(BACKGROUND_MENU, (WINDOW_WIDTH, WINDOW_HEIGHT))      
            display.blit(image, (0, 0))  
            play_button.draw(display)
            display.blit(titre, titre_rectangle)

        elif world.state == "jeu":
            world.draw()
            for farmer in world.farmers:
                farmer.draw_path()
            player.draw()
            player.action()
            for farmer in world.farmers:
                farmer.draw()
                
        pygame.display.update()
        clock.tick(FPS)


    # On quitte pygame
    pygame.quit()


# On lance la fonction principale
main()
