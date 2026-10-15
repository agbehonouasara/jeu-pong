import pygame
 # importer les biblioèque dont j'ai besion
import  parametres
import jeu

def main():
    pygame.init() 
    screen = pygame.display.set_mode((parametres.WIDTH, parametres.HEIGHT))
    screen.fill(parametres.COULEUR_FOND)
    jeu.run()

if __name__ == "__main__":
    main()
   

#initialisation de la bibliotèque 

