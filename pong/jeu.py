import pygame
import sys
from parametres import raq1, COULEUR_FOND, raq2, fenetre, police, BLANC,  balle,  RAQ_COLOR, HEIGHT, WIDTH, MODES, reglages
from pathlib import Path
#la partie option 
def options():
    from page_de_jeu import Button, TITRE, BUTTON, background, NOIR   # import local
    ecran = fenetre
    clock = pygame.time.Clock()
    boutons = [Button(nom, 250 + i * 75, nom) for i, nom in enumerate(MODES)]
    boutons.append(Button("Retour", 250 + len(MODES) * 75, "retour"))

    while True:
        clock.tick(60)
        mouse_pos = pygame.mouse.get_pos()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                for btn in boutons:
                    if btn.rect.collidepoint(event.pos):
                        if btn.action == "retour":
                            return True
                        reglages["mode"] = btn.action
                        
                        for n in (3, 2, 1):
                            ecran.blit(background, (0, 0))
                            texte = TITRE.render(f"Demarrage dans {n}", True, BLANC)
                            ecran.blit(texte, texte.get_rect(center=(WIDTH // 2, HEIGHT // 2)))
                            pygame.display.flip()
                            pygame.time.delay(1000)
                        run()
                        return True     # retour à l'accueil

        ecran.blit(background, (0, 0))
        titre = TITRE.render("CHOISIS UN MODE", True, BLANC)
        ombre = TITRE.render("CHOISIS UN MODE", True, NOIR)
        ecran.blit(ombre, (WIDTH // 2 - titre.get_width() // 2 + 3, 103))
        ecran.blit(titre, (WIDTH // 2 - titre.get_width() // 2, 100))

        actuel = BUTTON.render("Mode actuel : " + reglages["mode"], True, BLANC)
        ecran.blit(actuel, (WIDTH // 2 - actuel.get_width() // 2, 190))

        for btn in boutons:
            btn.draw(ecran, mouse_pos)
        pygame.display.flip()

def run():
    print("jeu.run démarre, mode :", reglages["mode"])
    clock = pygame.time.Clock()
    config = MODES[reglages["mode"]]
    vitesse_depart, vitesse_max = config["vitesse"], config["vmax"]
    score_max = config["score_max"]
    vitesse = vitesse_depart
    vx, vy = vitesse, vitesse
    score1, score2 = 0, 0
    raq1.centery = HEIGHT // 2
    raq2.centery = HEIGHT // 2
    balle.center = (WIDTH // 2, HEIGHT // 2)
    BASE_DIR = Path(__file__).resolve().parent

    fond = pygame.image.load(BASE_DIR / "assets" / "fond.jpg")
    fond = pygame.transform.scale(fond, (WIDTH, HEIGHT))
  #les plateaux
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        touches =  pygame.key.get_pressed()
        if touches[pygame.K_s] and raq1.top > 0:
            raq1.y -= 5
        if touches[pygame.K_w] and raq1.bottom < HEIGHT:
            raq1.y += 5
        if touches[pygame.K_UP] and raq2.top > 0:
            raq2.y -= 5
        if touches[pygame.K_DOWN] and raq2.bottom < HEIGHT:
            raq2.y += 5

        balle.x += vx
        balle.y += vy

        if balle.top <= 0 or balle.bottom >= HEIGHT:
            vy = -vy

        # Collision des balles avec las raquettes
        if balle.colliderect(raq1):
            vitesse = min(vitesse + 1, vitesse_max)
            balle.left = raq1.right
            vx = vitesse
            vy = vitesse if vy > 0 else -vitesse
        if balle.colliderect(raq2):
            balle.right = raq2.left
            vx = -vitesse

        #si la balle sort alors un point est ajouter a l'adversaie 
        if balle.left <= 0:
            score2 += 1
            balle.center = (WIDTH // 2, HEIGHT // 2)
            vitesse = vitesse_depart
            vx = vitesse
            vy = vitesse

       
        
        if balle.right >= WIDTH:
            score1 += 1
            balle.center = (WIDTH // 2, HEIGHT // 2)
            vitesse = vitesse_depart
            vx  = -vitesse
            vy= vitesse

        if score1 >= score_max or score2 >= score_max:
            gagnant = "Joueur 1" if score1 >= score_max else "Joueur 2"
            fenetre.blit(fond, (0, 0))
            message = police.render(gagnant + " a gagné !", True, RAQ_COLOR)
            fenetre.blit(message, message.get_rect(center=(WIDTH // 2, HEIGHT // 2)))
            pygame.display.flip()
            pygame.time.delay(3000)
            return 
         #ecran   
        fenetre.blit(fond, (0, 0))
        pygame.draw.rect(fenetre, RAQ_COLOR, raq1)
        pygame.draw.rect(fenetre, RAQ_COLOR, raq2)
        pygame.draw.circle(fenetre, RAQ_COLOR, balle.center, balle.width // 2)


        # AFFICHER LES SCORE
        texte1 = police.render(f"Joueur 1 : {score1}", True, BLANC)
        texte2 = police.render(f"Joueur 2 : {score2}", True, BLANC)
        fenetre.blit(texte1, (30, 20))
        fenetre.blit(texte2, (WIDTH - texte2.get_width() - 30, 20))


# raffirchement de l'écran et limite de vitesse de rafraichissement
        pygame.display.flip()
        clock.tick(50)