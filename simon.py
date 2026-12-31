import random # module aléatoire
import string # module 
import time # module de temps
import os #interagis avec le système d'exploitation

def sequence_generer(longeur=10):
    """
Génère une séquence de `length` caractères aléatoires de la table Ascii.

    Argument:
        length (int): La longueur de la séquence à générer. Ici c'est 10 en longeur

    Return:
        list: Une liste de caractères aléatoires.
        """
    sequence = []
    for l in range(longeur):
        caractere = string.ascii_uppercase + "ANDBGHIKOV" # Caractère de la table Ascii choisie aléatoirement 
        sequence.append(random.choice(caractere))
    return sequence
# Cette fonction génère une séquence de `length` caractères aléatoires de la table Ascii.

# Affiche `n` caractères de la séquence, un par un avec un délai d'une seconde.


def affichage_sequence(sequence, n):
    """
    Affiche `n` caractères de la séquence, un par un avec un délai d'une seconde.

    Argument:
        sequence (list): La séquence de caractères à afficher.
        n (int): Le nombre de caractères à afficher.
    """
    for i in range(n):
        print(sequence[i])
        time.sleep(1)  # délai de 1 seconde pour chaque caractère
        # Efface l'écran après chaque caractère (optionnel)
        print("\033[H\033[J", end="")  # Cette ligne efface le terminal sur certaines plateformes.

def play():
    """
L'utilisateur joue contre le programme qui choisit de manière aléatoire une suite de caractères.
 Au début, le programme propose un caractère que le joueur doit reproduire. 
 Ensuite, à chaque itération, un caractère supplémentaire est ajouté.
Le score s'incrémente aussi un point par bonne réponse de mémorisation.
Le jeu s'arrête lorsque l'utilisateur fais une erreur ou lorsque la séquence est entièrement reproduite ! 
"""
    sequence = sequence_generer()  # Génère une séquence de 10 caractères
    print("Le jeu 'Simon' c'est un jeu de mémoire dans le but d'améliorer la mémorisation de chaque individus. Les règles du jeux sont simples. ")
    time.sleep(4)
    print("Le joueur doit suivre la chaine de lettre décidé aléatoirement et à chaque tour s'ajoute une nouvelle lettre à mémoriser. Bonne chance !")
    time.sleep(5)
    print("Bienvenue au jeu de Simon !")
    time.sleep(4)
    score = 0
    
    while score < len(sequence):
        # Affiche la séquence jusqu'au score actuel + 1
        affichage_sequence(sequence, score + 1)
        
        # Demande à l'utilisateur de reproduire la séquence affichée
        user_input = input("Reproduisez la séquence: ").strip()
        
        # Vérifie si l'entrée de l'utilisateur est correcte
        if user_input == ''.join(sequence[:score + 1]):
            print("Correct !")
            score += 1
        else:
            print(f"Incorrect. Votre score est de {score}.")
            break
    
    if score == len(sequence):
        print("Félicitations ! Vous avez réussi à reproduire toute la séquence.")
    else:
        print(f"Jeu terminé. Votre score final est {score}.")

# Lancer le jeu
play()

#Palier 4, gestion score : 

# Lecture des scores depuis le fichier
score = []
if os.path.exists("score.txt"):
  with open("score.txt", "r") as mon_fichier:
    for gestion_score in mon_fichier:
      gestion_score = gestion_score.strip()
      if gestion_score.isdigit():
        score.append(int(gestion_score))

print(f"Scores actuels : {score}")

# Ajout d'un nouveau score 
nouveau_score = int(input("Entrez le nouveau score: "))
pseudo = input("Entre un pseudonyme: ")
score.append(nouveau_score) #On ajoute le nouveau score 

# Écriture des scores dans le fichier
with open("score.txt", "w") as mon_fichier:
  for s in score:
    mon_fichier.write(str(s) + "\n")

with open("scores.txt", "a") as mon_fichier: #Ouvrir fichier en mode ajout
   mon_fichier.write(f"Scores - pseudo mis a jour : {pseudo}; {score}")