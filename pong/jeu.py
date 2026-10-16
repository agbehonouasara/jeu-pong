import pygame
import sys
from parametres import raq1, COULEUR_FOND, raq2, fenetre, police, BLANC, touches, balle, RAQ1_VITESSE, RAQ2_VITESSE, RAQ_1, RAQ_2, RAQ_COLOR, HEIGHT, WIDTH
def run():
    clock = pygame.time.Clock()
    RAQ1_VITESSE, RAQ2_VITESSE = 7, 7
    score1, score2 = 0, 0
    print ("run démarre")
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        if touches[pygame.K_w] and raq1.top > 0:
            raq1.y -= 10
        if touches[pygame.K_s] and raq1.bottom < HEIGHT:
            raq1.y += 10
        if touches[pygame.K_UP] and raq2.top > 0:
            raq2.y -= 10
        if touches[pygame.K_DOWN] and raq2.bottom < HEIGHT:
            raq2.y += 10

        if balle.top <= 0 or balle.bottom >= HEIGHT:
            RAQ2_VITESSE = -RAQ2_VITESSE

        # Collision des balles avec las raquettes
        if balle.colliderect(raq1) or balle.colliderect(raq2):
            RAQ1_VITESSE = -RAQ1_VITESSE

        #si la balle sort alors un point est ajouter a l'adversaie 
        if balle.left <= 0:
            score2 += 1
            balle = pygame.Rect(WIDTH // 2 - 15, HEIGHT // 2 - 15, 30, 30)
            RAQ1_VITESSE = 7

        if balle.right <= WIDTH:
            score1 += 1
            balle = pygame.Rect(WIDTH // 2 - 15, HEIGHT // 2 - 15, 30, 30)
            RAQ2_VITESSE = 7

         #ecran   
        fenetre.fill((COULEUR_FOND))
        pygame.draw.rect(fenetre, BLANC, balle)
        pygame.draw.rect(fenetre, BLANC, balle)

        # AFFICHER LES SCORE
        texte1 = police.render(str(score1), True, BLANC)
        texte2 = police.render(str(score2), True, BLANC)
        fenetre.blit(texte1, (WIDTH // 4, 20))
        fenetre.blit(texte2, (3 * WIDTH // 4 - 20, 20))
# raffirchement de l'écran et limite de vitesse de rafraichissement
    pygame.display.flip()
    Clock.tick(50)