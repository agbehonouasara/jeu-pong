# jeu-pong
projet bonus

## Lancer le jeu sous Windows

Ouvre PowerShell dans le dossier `jeu-pong`, qui contient le dossier `pong`.

### Première installation

Si l’environnement `.venv` est déjà configuré, passe directement au lancement.
Sinon, installe Python (version testée 3.14.3), puis exécute ces commandes dans l’ordre.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install pygame-ce==2.5.8
```

### Démarrer le jeu

Depuis le dossier `jeu-pong`, entre dans `pong` pour que le jeu trouve sa police de caractères, puis lance le jeu.

```powershell
Set-Location .\pong
..\.venv\Scripts\python.exe .\pong_game.py
```

# les docs utiliser 

https://liora.io/pygame-tout-savoir
pour l'installation de la bibliotèque de pygame et sur son utilisation 

https://my.numworks.com/python/marius-layan/pong

https://labex.io/fr/tutorials/python-classic-pong-game-using-python-and-pygame-298856

https://silanus.fr/nsi/premiere/pong/pong.html

:https://www.mycompiler.io/view/40DDeRd4fuS

https://www.johan-segura.fr/mathsoup.xyz/content/Informatique/Python/pong.html

https://openclassrooms.com/forum/sujet/pygame-pong-gestion-2-palettes

https://www.youtube.com/watch?v=iJ7DDqaGbG4


# utilisation de l'ia pour gerer la bibliotèque 
je ne suis pas un génie non plus donc je ne fais pas de la magie pour gerer une bibliotèque que je ne connait pas merci bien 

# passons à la suite 

le projet sera divisé en plusieur fichier afin de pouvoir gerer les erreur et plus de lisibiliter (je ne sais pas si ça se dit  fin bref )

différent fichier 
-> pong_game
-> parametres
-> jeu 

ensuite logique c'est facile de devinez a quoi sert chque fichier 

# next 
(entre temps j'organise aussi un anniv surprise donc ne me demandez pas la lune)

# les règles du jeu (c'est du copier coller de l'exercice flemme pour le reste )
Mode 2 joueurs local : Deux joueurs sur le même clavier
Mode 2 joueurs réseau : Jouer via le réseau local/internet (client-serveur avec sockets)
Mode 4 joueurs : Terrain carré avec une raquette par côté, dernier survivant gagne
Powerups : Items aléatoires (vitesse, taille de raquette, multi-balles)
Système de score : Sauvegarde du meilleur score

# LES COULEURS 
j'ai chercher les couleurs avec l'ia 
