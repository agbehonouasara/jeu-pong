import pygame
# configurons l'espace de jeu 
WIDTH = 600
HEIGHT = 400
FPS = 60
# définition des couleurs de l'interface
NOIR = (0, 0, 0)
BLANC = (255, 255, 255)
BLEU = (0, 0, 255)
ORANGE = (255, 165, 0)
COULEUR_FOND = (50, 50, 50)

# configurorns la fenetrre du jeu 
ecran = pygame.display.set_mode((LARGEUR, HAUTEUR))
pygame.display.set_caption("Jeu de Pong")
horloge = pygame.time.Clock()