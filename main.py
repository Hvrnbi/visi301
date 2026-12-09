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
    pygame.joystick.init()
    if pygame.joystick.Joystick.__sizeof__() != 56:
        print(pygame.joystick.Joystick.__sizeof__())
        joy = pygame.joystick.Joystick(0)
        joy.init()  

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
                    if world.farmers_have_to_move:
                        farmers_control(world, player, display)

                        for farmer in world.farmers:
                            farmer.action()
                        world.farmers_have_to_move = False

                elif event.type == pygame.JOYAXISMOTION:
                    if abs(event.value) > 0.2:
                        msg = f"Axes {event.axis} : {event.value}"
                        print(msg)

                        if event.axis == 1:
                            if event.value < 0:
                                if player.moving:
                                    player.move("up")
                                print("haut")
                            else:
                                if player.moving:
                                    player.move("down")
                                print("bas")
                        else:
                            if event.value < 0:
                                if player.moving:
                                    player.move("left")
                                print("gauche")
                            else:
                                if player.moving:
                                    player.move("right")
                                print("droite")

                    # On gère la création et les actions des fermiers
                    if world.farmers_have_to_move:
                        farmers_control(world, player, display)

                        for farmer in world.farmers:
                            farmer.action()
                        world.farmers_have_to_move = False

                elif event.type == pygame.JOYBUTTONDOWN:
                    msg = f"Bouton {event.button}"
                    print(msg)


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


# TODO Condition de défaite : bloqué, vérifier si dans les derniers mouvements le joueur bouge et si ce n'est pas le cas, si il a essayé toutes les touches
# TODO Améliorer les collisions joueur fermier quand le fermier vérifie si le joueur est sur les tuiles devant lui dans des résolutions bizarres -> si possible trouver un moyen de find la next tuile précisément
# TODO Condition de victoire : encercler le fermier de poussins costauds -> vérifier si dans toutes les cases autour de lui (on les connait) il n'y a que des poussins costauds
# TODO gérer trous où on peut pas passer pousins