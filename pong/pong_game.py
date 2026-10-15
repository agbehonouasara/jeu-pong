import pygame
 # importer les biblioèque dont j'ai besion
import page_de_jeu
import  parametres
import jeu

def main():
    pygame.init() 
    ecran = pygame.display.set_mode((parametres.WIDTH, parametres.HEIGHT))
    ecran.fill(parametres.COULEUR_FOND)
    if page_de_jeu(ecran):
        jeu.run()

if __name__ == "__main__":
    main()
   

#initialisation de la bibliotèque 

