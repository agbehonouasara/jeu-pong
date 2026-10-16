#initialisation de la bibliotèque 
 # importer les biblioèque dont j'ai besion et les fichier requis
import  pygame
import page_de_jeu
# import parametres
import jeu

def main():
    pygame.init() 
    while page_de_jeu.run():

    # ecran = pygame.display.set_mode((parametres.WIDTH, parametres.HEIGHT))
    # print("accueil démarre")
        resultat = page_de_jeu.run()
    # print("accueil terminé, résultat :", resultat)
        if resultat:
            jeu.run()
    pygame.quit()

if __name__ == "__main__":
    main()
   



