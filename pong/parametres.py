from pathlib import Path
import pygame
pygame.init()
# configurons l'espace de jeu 
WIDTH = 900
HEIGHT = 600
FPS = 60
# définition des couleurs de l'interface
BLANC = (255, 255, 255)
# BLEU = (0, 0, 255)
# ORANGE = (255, 165, 0)
BASE_DIR = Path(__file__).resolve().parent

COULEUR_FOND = pygame.image.load(BASE_DIR / "assets" / "fond.jpg")
COULEUR_FOND = pygame.transform.scale(COULEUR_FOND, (WIDTH, HEIGHT))
  #les plateaux
RAQ_1 = 10
RAQ_2 = 60
# RAQ1_VITESSE = 7
# RAQ2_VITESSE = 7
RAQ_COLOR =  (101, 67, 33) 

#initialisation des tablette
raq1 = pygame.Rect(0, HEIGHT / 2 - RAQ_2 / 2, RAQ_1, RAQ_2)
raq2 = pygame.Rect(WIDTH - RAQ_1, HEIGHT / 2 - RAQ_2 / 2, RAQ_1, RAQ_2)
balle = pygame.Rect(WIDTH // 2 - 15, HEIGHT // 2 - 15, 30, 30)
# configurorns la fenetrre du jeu 
fenetre = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Jeu de SARA  aka la star ")
horloge = pygame.time.Clock()
# SCORE_MAX = 7
# #score de base
# score1 = 0
# score2 = 0

# balle.x += RAQ1_VITESSE
# balle.y += RAQ2_VITESSE

police = pygame.font.Font(None, 62)

#mouvement de la raquettes
# touches =  pygame.key.get_pressed()
# oprtions du jeu
MODES = {
    "Facile":    {"vitesse": 4, "vmax": 8, "score_max": 5},
    "Normal":    {"vitesse": 5, "vmax": 15, "score_max": 8},
    "Difficile": {"vitesse": 6, "vmax": 20, "score_max": 15},
}
reglages = {"mode": "Normal"}

