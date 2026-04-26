import random
print(          "--- Bienvenue dans notre espace diversement ---       ")
listFilms = ("Le Parrain", "La Liste de Schindler", "Le Seigneur des Anneaux", "Fight Club", "Forrest Gump", "Inception", "Interstellar", "The Dark Knight", "Pulp Fiction", "Matrix", "Gladiator", "Le Silence des Agneaux", "Titanic", "Shutter Island", "Parasite", "Le Pianiste", "Seven", "Goodfellas", "Angry Men", "The Truman Show", "Eternal Sunshine of the Spotless Mind", "A Beautiful Mind", "Gran Torino", "Memento", "Requiem for a Dream", "The Prestige", "Blade Runner 2049", "Mad Max : Fury Road", "Her", "The Social Network", "Into the Wild", "Léon", "Le Loup de Wall Street", "Oppenheimer", "Dune")
listUtilisateur = []
print("Deux options vous sont offertes")
print("Option 1 : Un seul visionneurs")
print("Option 2 : Plusieurs visionneurs")
numOption = int(input("Choisissez votre option (1 ou 2):"))
if numOption < 1 or numOption > 2:
        print("Error, choisir (1 ou 2) uniquement")
        exit ()
if numOption == 1:
    nomUtilisateur = input("Entrez votre nom:") 
    prenomUtilisateur = input("Entrez votre prenom:")
    ageUtilisateur = int(input("Entrez votre age:"))
    infoUtilisateur = {
        "Nom" : nomUtilisateur,
        "Prenom" : prenomUtilisateur,
        "Age" : ageUtilisateur
        }
    listUtilisateur.append(infoUtilisateur)
    print(listUtilisateur)
else:
    nbreVisio = int(input("Entrez le nombre de visionneur(s):"))
    for i in range (1, nbreVisio + 1):
            print(f"Utilisateur {i}")
            nomUtilisateur = input(f"Entrez votre nom:") 
            prenomUtilisateur = input(f"Entrez votre prenom:")
            ageUtilisateur = int(input("Entrez votre age:"))
            infoUtilisateur = {
                "Nom" : nomUtilisateur,
                "Prenom" : prenomUtilisateur,
                "Age" : ageUtilisateur
                }
            listUtilisateur.append(infoUtilisateur)
    print(listUtilisateur)
nomFilms = random.choices(listFilms)
oui, non = "oui", "non" 
print(f"Aimez-vous ce film ?")
print(nomFilms)
reponse = input("Donnez votre reponse (oui ou non):")
compT = 0
while reponse == non and compT < 3:
    nomFilms = random.choice(listFilms)
    print(f"Autres propositons: {nomFilms.upper()}")
    reponse = input("Donnez votre reponse (oui ou non):")
if reponse == oui: 
    print ("Bon visionnage a vous monsieur ou madame")
print(f"Monsieur {nomUtilisateur} vous avez choisi comme film {nomFilms}")
suggestions = input("Avez-vous des suggestions ?")
if suggestions == non:
    print("OK ")
else:
    print("Allez donnez-le")