import pygame, sys
from pygame.locals import * # Import des constantes de pygame
from world import World
from variables import *
from player import *
from farmer import *
from button import *
    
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

    play_button1 = Button(WINDOW_WIDTH//7, WINDOW_HEIGHT//12, WINDOW_WIDTH//2 - (WINDOW_WIDTH//14), WINDOW_HEIGHT//2 - (WINDOW_HEIGHT//24), "Niveau 1", display, world) 
    play_button2 = Button(WINDOW_WIDTH//7, WINDOW_HEIGHT//12, WINDOW_WIDTH//2 - (WINDOW_WIDTH//14), WINDOW_HEIGHT//1.65 - (WINDOW_HEIGHT//24), "Niveau 2", display, world) 
    play_button3 = Button(WINDOW_WIDTH//7, WINDOW_HEIGHT//12, WINDOW_WIDTH//2 - (WINDOW_WIDTH//14), WINDOW_HEIGHT//1.40 - (WINDOW_HEIGHT//24), "Niveau 3", display, world) 

    # Horloge du jeu
    clock = pygame.time.Clock()

    player = Player(world.pos_list[1]["x"], world.pos_list[1]["y"], world, display) # On initialise le joueur sur la première tuile en dessous du nid


    ### Fonctions ###

    def control_farmers_actions(lvl: int):
        if world.farmers_have_to_move:
            farmers_control(world, lvl, player, display)
            for farmer in world.farmers:
                farmer.action()
            world.farmers_have_to_move = False

    def control_levels(lvl: int):
        """Permet de gérer les périfériques et leurs conséquences"""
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
            control_farmers_actions(lvl)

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
            control_farmers_actions(lvl)

        elif event.type == pygame.JOYBUTTONDOWN:
            msg = f"Bouton {event.button}"
            print(msg)

    def control_tick_actions(lvl: int):
        if lvl == 0:
            image = pygame.transform.scale(BACKGROUND_MENU, (WINDOW_WIDTH, WINDOW_HEIGHT))      
            display.blit(image, (0, 0))  
            play_button1.draw(display)
            play_button2.draw(display)
            play_button3.draw(display)
            display.blit(titre, titre_rectangle)

        else :
            world.draw()
            for farmer in world.farmers:
                farmer.draw_path()
            player.draw()
            player.action()
            for farmer in world.farmers:
                farmer.draw()
    
    ### Boucle principale ###

    while True:

        # On gère les évènements
        for event in pygame.event.get():

            if world.state == 0:
                play_button1.clicked(event, 1)
                play_button2.clicked(event, 2)
                play_button3.clicked(event, 3)

            elif world.state == 1:
                control_levels(1)
            elif world.state == 2:
                control_levels(2)
            elif world.state == 3:
                control_levels(3)


            # Fermeture du jeup
            if event.type == QUIT:
                pygame.quit()
                sys.exit()

        # À chaque tick on fait ce qu'il y a là
        display.fill(BACKGROUND_COLOR)
        if world.state == 0:
            control_tick_actions(0)

        elif world.state == 1:
            control_tick_actions(1)

        elif world.state == 2:
            control_tick_actions(2)

        elif world.state == 3:
            control_tick_actions(3)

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