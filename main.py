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

    # Création du texte
    titres_font = pygame.font.Font(None, WINDOW_WIDTH // 24)
    font = pygame.font.Font(None, WINDOW_WIDTH // 48)
    titre = titres_font.render("The Chick Parade", True, (255,  255, 255))
    titre_rectangle = titre.get_rect()
    titre_rectangle.center = (WINDOW_WIDTH//2, WINDOW_HEIGHT//4)

    titre_regle = titres_font.render("Règles", True, (255,  255, 255))
    titre_regle_rectangle = titre_regle.get_rect()
    titre_regle_rectangle.center = (WINDOW_WIDTH//2, WINDOW_HEIGHT//4)

    rectangle = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT//2.2), pygame.SRCALPHA)
    rectangle.fill((0, 0, 0, 220))

    #___________________________________________________________________________________________________________________________________________________________________
    #___________________________________________________________________________________________________________________________________________________________________
    #___________________________________________________________________________________________________________________________________________________________________

    line1 = font.render("Bienvenue sur The Chick Parade !", True, (255,  255, 255))
    line1_rectangle = line1.get_rect()
    line1_rectangle.center = (WINDOW_WIDTH//2, WINDOW_HEIGHT*0.35)

    line2 = font.render("Dans ce jeu, vous incarnerez une poule ayant pour objectif d'attraper un fermier en l'entourant avec votre file de poussins !", True, (255,  255, 255))
    line2_rectangle = line2.get_rect()
    line2_rectangle.center = (WINDOW_WIDTH//2, WINDOW_HEIGHT*0.40)

    line3 = font.render("Pour obtenir des poussins, vous devrez manger des graines, et protéger l'oeuf jusqu'à ce qu'il éclose.", True, (255,  255, 255))
    line3_rectangle = line3.get_rect()
    line3_rectangle.center = (WINDOW_WIDTH//2, WINDOW_HEIGHT*0.45)

    line4 = font.render("Attention, des fermiers malveillants voudront récupérer votre oeuf, il sera de votre devoir de les bloquer en vous mettant devant !", True, (255,  255, 255))
    line4_rectangle = line4.get_rect()
    line4_rectangle.center = (WINDOW_WIDTH//2, WINDOW_HEIGHT*0.50)

    line5 = font.render("Si vous mangez des graines alors qu'un oeuf existe déjà, un de vos poussins deviendra costaud ! Il vous aidera à faire fuir les fermiers !", True, (255,  255, 255))
    line5_rectangle = line5.get_rect()
    line5_rectangle.center = (WINDOW_WIDTH//2, WINDOW_HEIGHT*0.55)

    line6 = font.render("Au bout de 3 oeufs volés, vous perdrez la partie :( ", True, (255,  255, 255))
    line6_rectangle = line6.get_rect()
    line6_rectangle.center = (WINDOW_WIDTH//2, WINDOW_HEIGHT*0.60)

    line7 = font.render("Mais si vous réussissez à entourer un fermier avec vos poussins, vous gagnez !", True, (255,  255, 255))
    line7_rectangle = line7.get_rect()
    line7_rectangle.center = (WINDOW_WIDTH//2, WINDOW_HEIGHT*0.65)

    line8 = font.render("PS : certains fermiers seront plus coriaces que d'autres !", True, (255,  255, 255))
    line8_rectangle = line8.get_rect()
    line8_rectangle.center = (WINDOW_WIDTH//2, WINDOW_HEIGHT*0.70)


    play_button1 = Button(WINDOW_WIDTH//7, WINDOW_HEIGHT//12, WINDOW_WIDTH//2 - (WINDOW_WIDTH//14), WINDOW_HEIGHT//2 - (WINDOW_HEIGHT//24), "Niveau 1", 1, display, world) 
    play_button2 = Button(WINDOW_WIDTH//7, WINDOW_HEIGHT//12, WINDOW_WIDTH//2 - (WINDOW_WIDTH//14), WINDOW_HEIGHT//1.65 - (WINDOW_HEIGHT//24), "Niveau 2", 2, display, world) 
    play_button3 = Button(WINDOW_WIDTH//7, WINDOW_HEIGHT//12, WINDOW_WIDTH//2 - (WINDOW_WIDTH//14), WINDOW_HEIGHT//1.40 - (WINDOW_HEIGHT//24), "Niveau 3", 3, display, world) 
    rule_button = Button(WINDOW_WIDTH//10, WINDOW_HEIGHT//20, WINDOW_WIDTH - (WINDOW_WIDTH//14) - (WINDOW_WIDTH//10//3), (WINDOW_WIDTH//20//3), "Règles", 4, display, world)
    lobby_button = Button(WINDOW_WIDTH//10, WINDOW_HEIGHT//20, WINDOW_WIDTH - (WINDOW_WIDTH//14) - (WINDOW_WIDTH//10//3), (WINDOW_WIDTH//20//3), "Menu", 0, display, world)

    world.button_list.append(lobby_button)
    world.button_list.append(play_button1)
    world.button_list.append(play_button2)
    world.button_list.append(play_button3)
    world.button_list.append(rule_button)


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

        if lvl != 0 and lvl != 4:
            if world.button_list[0].is_clicked(event):
                main()

        elif lvl == 4:
            world.button_list[0].clicked(event)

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
            for button in world.button_list[1:]: 
                button.draw(display)
            display.blit(titre, titre_rectangle)

        elif lvl == 4:
            image = pygame.transform.scale(BACKGROUND_MENU, (WINDOW_WIDTH, WINDOW_HEIGHT))    
            display.blit(image, (0, 0)) 
            display.blit(rectangle, (0, WINDOW_HEIGHT*0.30))
            display.blit(titre_regle, titre_regle_rectangle)
            world.button_list[0].draw(display)
            display.blit(line1, line1_rectangle)
            display.blit(line2, line2_rectangle)
            display.blit(line3, line3_rectangle)
            display.blit(line4, line4_rectangle)
            display.blit(line5, line5_rectangle)
            display.blit(line6, line6_rectangle)
            display.blit(line7, line7_rectangle)
            display.blit(line8, line8_rectangle)

        elif lvl == 5:
            image = pygame.transform.scale(WIN_PICTURE, (WINDOW_WIDTH, WINDOW_HEIGHT))      
            display.blit(image, (0, 0))
            world.button_list[0].draw(display)

        elif lvl == 6:
            image = pygame.transform.scale(LOOSE_PICTURE, (WINDOW_WIDTH, WINDOW_HEIGHT))      
            display.blit(image, (0, 0))
            world.button_list[0].draw(display)
    #___________________________________________________________________________________________________________________________________________________________________
    #___________________________________________________________________________________________________________________________________________________________________
    #___________________________________________________________________________________________________________________________________________________________________
        else :
            world.draw()
            for farmer in world.farmers:
                farmer.draw_path()
            player.draw()
            player.action()
            for farmer in world.farmers:
                farmer.draw()
            world.button_list[0].draw(display)
    
    ### Boucle principale ###

    while True:

        # On gère les évènements
        for event in pygame.event.get():

            if world.state == 0:
                for button in world.button_list[1:]:
                    button.clicked(event)

            elif world.state == 1:
                control_levels(1)
            elif world.state == 2:
                control_levels(2)
            elif world.state == 3:
                control_levels(3)
            elif world.state == (4):
                control_levels(4)
            elif world.state == (5):
                control_levels(5)
            elif world.state == (6):
                control_levels(6)


            # Fermeture du jeup
            if event.type == QUIT:
                pygame.quit()
                sys.exit()

        # À chaque tick on fait ce qu'il y a là
        display.fill(BACKGROUND_COLOR)

        for button in world.button_list:
            button.hover()
                
        if world.state == 0:
            control_tick_actions(0)

        elif world.state == 1:
            control_tick_actions(1)

        elif world.state == 2:
            control_tick_actions(2)

        elif world.state == 3:
            control_tick_actions(3)

        elif world.state == 4:
            control_tick_actions(4)

        elif world.state == 5:
            control_tick_actions(5)
        
        elif world.state == 6:
            control_tick_actions(6)

        pygame.display.update()
        clock.tick(FPS)


    # On quitte pygame
    pygame.quit()


# On lance la fonction principale
main()


# TODO Améliorer les collisions joueur fermier quand le fermier vérifie si le joueur est sur les tuiles devant lui dans des résolutions bizarres -> si possible trouver un moyen de find la next tuile précisément
