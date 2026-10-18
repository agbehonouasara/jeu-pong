# page d'acceuil c'est pour le fun
import pygame
from pathlib import Path
from parametres import fenetre as ecran

# l'espace du jeu 
# configurorns la fenetrre du jeu
BASE_DIR = Path(__file__).resolve().parent
 
WIDTH = 900
HEIGHT = 600
ecran = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Jeu de SARA  aka la star ")

# les couleurs utiliser et le background
background = pygame.image.load(BASE_DIR / "assets" / "dodo.jpg")
background = pygame.transform.scale(background, (WIDTH, HEIGHT))

BLANC = (255, 255, 255)
BLEU_CIEL = (   0, 80, 200, 100)
CIEL = (0, 120, 255, 160)
NOIR = (0,0,0,)

# police a utiliser
pygame.font.init()
try:
    TITRE = pygame.font.Font("assets/pixels.ttf", 42)
    BUTTON = pygame.font.Font("assets/pixels.ttf", 16)

except (FileNotFoundError, OSError):
    TITRE = pygame.font.SysFont(None, 42)
    BUTTON = pygame.font.SysFont(None, 16)

class Button:
    def __init__(self,text,center_y,action, width = 250, height = 60):
        self.text = text
        self.action = action
        self.center_y = center_y
        self.width = width
        self.height = height
        self.rect = pygame.Rect((0,0,self.width, self.height))
        self.rect.center = (WIDTH//2,center_y)

    def draw(self, win, mouse_pos):
        is_hover = self.rect.collidepoint(mouse_pos)
        color = BLEU_CIEL if is_hover else CIEL
        
        Button_surface = pygame.Surface((self.width,self.height), pygame.SRCALPHA)
        pygame.draw.rect(Button_surface, color, (0,0,self.width, self.height), border_radius=14)
        win.blit(Button_surface, self.rect)

        #ombre noir
        surf = BUTTON.render(self.text, True, NOIR)
        rect_y = surf.get_rect(center=self.rect.center)
        win.blit(surf, (rect_y.x + 2, rect_y.y + 2))

        #texte blanc
        surf = BUTTON.render(self.text, True, BLANC)
        rect_y = surf.get_rect(center=self.rect.center)
        win.blit(surf, rect_y)

    def is_clicked(self, mouse_pos, mouse_pressed):
        return self.rect.collidepoint(mouse_pos) and mouse_pressed[0]

# liste des boutons qu'on va utiliser
buttons = [
    Button("Nouvelle Partie", 335, "new"),
    # Button("Charger une Partie", 345, "load"),
    Button("Options", 410, "options"),
    Button("Quitter", 480, "quit")
]

def  run():
    running = True
    clock = pygame.time.Clock()
    while running:
        clock.tick(60)
        ecran.blit(background, (0,0))

        mouse_pos = pygame.mouse.get_pos()
        mouse_pressed = pygame.mouse.get_pressed()

        title = TITRE.render("LE JEU PONG ~by Sara~", True, BLANC)
        noir = TITRE.render("LE JEU PONG ~by Sara~", True, NOIR)
        ecran.blit(noir, (WIDTH//2 - title.get_width()//2 + 3, 103))
        ecran.blit(title, (WIDTH//2 - title.get_width()//2, 100))
        
        for btn in buttons:
            btn.draw(ecran, mouse_pos)
            if btn.is_clicked(mouse_pos, mouse_pressed):
                pygame.time.delay(200)
                if btn.action == "new":
                    print("Nouvelle Partie")
                    return True
                # elif btn.action == "load":
                #     print("Charger la partie")
                elif btn.action == "options":
                    import jeu
                    if not jeu.options():
                        return False
                    while pygame.mouse.get_pressed()[0]:
                        pygame.event.pump()
                    print("Options")      # on rend la main à pong_game.py
                elif btn.action == "quit":
                    return False
           
            # if btn.action == "new":
            #     print("Nouvelle Partie")
            #     pygame.quit()
            #     subprocess.run(['python', "pong_game.py"])
            #     sys.exit()
            # elif btn.action == "load":
            #     print("Charger la partie")
            # elif btn.action == "options":
            #     print("Options")
            # elif btn.action == "quit":
            #     running = False

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        pygame.display.flip()
    
