#initialisation de la bibliotèque 
 # importer les biblioèque dont j'ai besion et les fichier requis
import  parametres
import page_de_jeu

import jeu
import pygame

def main():
    pygame.init() 
    ecran = pygame.display.set_mode((parametres.WIDTH, parametres.HEIGHT))
    if page_de_jeu.run():
        jeu.run()
    pygame.quit()

if __name__ == "__main__":
    main()
   



