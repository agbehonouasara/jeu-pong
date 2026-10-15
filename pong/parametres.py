import pygame
# configurons l'espace de jeu 
WIDTH = 600
HEIGHT = 400
FPS = 60
# définition des couleurs de l'interface
BLANC = (255, 255, 255)
BLEU = (0, 0, 255)
ORANGE = (255, 165, 0)
COULEUR_FOND = (255, 209, 220)
  #les plateaux
RAQ_1 = 10
RAQ_2 = 60
RAQ_VITESSE = 5
RAQ_COLOR =  (101, 67, 33) 

raq1 = pygame.Rect(0, HEIGHT / 2 - RAQ_2 / 2, RAQ_1, RAQ_2)
raq2 = pygame.Rect(
 WIDTH - RAQ_1, HEIGHT / 2 - RAQ_2 / 2, RAQ_1, RAQ_2
)
# configurorns la fenetrre du jeu 
ecran = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Jeu de SARA  aka la star ")
horloge = pygame.time.Clock()