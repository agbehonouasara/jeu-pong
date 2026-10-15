# page d'acceuil c'est pour le fun
import pygame
import sys
import subprocess

# l'espace du jeu 
# configurorns la fenetrre du jeu 
WIDTH = 600
HEIGHT = 400
ecran = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Jeu de SARA  aka la star ")

# les couleurs utiliser et le background
background = pygame.image.load("/assets/dodo.png")
background = pygame.transform.scale(background, (WIDTH, HEIGHT))

BLANC = (255, 255, 255)
BLEU_CIEL = (   0, 80, 200, 100)
NOIR = (0,0,0,)

# police a utiliser
try:
    TITRE = pygame.font.Font("/assets/pixels.ttf", 72)
    BUTTON = pygame.font.Font("/assets/pixels.ttf", 36)

except:
    TITRE = pygame.font.SysFont(None, 72)
    BUTTON = pygame.font.SysFont(None, 36)

class Button:
    def __init__(self,text,center_y,action):
        self.text = text
        self.action = action
        self.center_y = center_y
        self.rect = pygame.Rect((0,0,self.widht,self.height))
        self.rect.center = (WIDTH//2,center_y)

    def draw(self, win, mouse_pos):
        is_hover = self.rect.collidepoint(mouse_pos)
        color = BLEU_CIEL
        Button_surface = pygame.Surface((self.widht,self.height), pygame.SRCALPHA)
        pygame.draw.rect(Button_surface, color, (0,0,self.widht, self.height), border_radius=14)
        win.blit(Button_surface, self.rect)

        text_surf = BUTTON.render(self.text, True, BLANC)
        text_rect = text_surf.get_rect(center=self.rect.center)

        text_surf = BUTTON.render(self.text, True, NOIR)
        win.blit(NOIR,(self.text_rect.x+2, text_rect.y+2))
        win.blit(text_surf, text_rect)

    def is_clicked(self, mouse_pos, mouse_pressed):
        return self.rect.collidepoint(mouse_pos) and mouse_pressed[0]

# liste des boutons qu'on va utiliser
buttons = [
    Button("Nouvelle Partie", 350, "new"),
    Button("Charger une Partie", 400, "load"),
    Button("Options", 480, "options"),
    Button("Quitter", 500, "quit")
]

running = True
clock = pygame.time.Clock()
while running:
    clock.tick(60)
    ecran.blit(background, (0,0))

    mouse_pos = pygame.mouse.get_pos()
    mouse_pressed = pygame.mouse.get_pressed()

    title = TITRE.render("jeu pong", True, BLANC)
    noir = TITRE.render("jeu pong", True, NOIR)
    ecran.blit(noir, (WIDTH//2 - title.get_width()//2 + 3, 103))
    ecran.blit(title, (WIDTH//2 - title.get_width()//2, 100))

    for btn in buttons:
        btn.draw(ecran, mouse_pos)
        if btn.is_clicked(mouse_pos, mouse_pressed):
            pygame.time.delay(200)
            if btn.action == "new":
                print("Nouvelle Partie")
                pygame.quit()
                subprocess.run(['python', "pong_game.py"])
                sys.exit()
            elif btn.action == "load":
                print("Charger la partie")
            elif btn.action == "options":
                print("Options")
            elif btn.action == "quit":
                running = False

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    pygame.display.flip()
pygame.quit()
print("C'est la fermeture du business donnez moi de l'argent pour la suite ")

