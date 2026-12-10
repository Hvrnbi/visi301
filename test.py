import pygame

pygame.init()
pygame.joystick.init()

screen = pygame.display.set_mode((640, 480))
font = pygame.font.Font(None, 32)

joy = pygame.joystick.Joystick(0)
joy.init()

msg = f"Joystick: {joy.get_name()}"
joystick_text = font.render(msg, True, (255, 255, 255))
msg = ""


while True:
    screen.fill((0, 0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit

        if event.type == pygame.JOYAXISMOTION:
            if abs(event.value) > 0.2:
                msg = f"Axes {event.axis} : {event.value}"
                print(msg)

        elif event.type == pygame.JOYBUTTONDOWN:
            msg = f"Bouton {event.button}"
            print(msg)

    screen.blit(joystick_text, (32, 64))
    text = font.render(msg, True, (0, 255, 0))
    screen.blit(text, (64, 128))
    pygame.display.flip()

    
