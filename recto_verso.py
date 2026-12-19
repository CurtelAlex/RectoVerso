

from random import randint, choice
import time as t

n=randint(5, 10)

def creer_liste(n):
    pions=[True]*n #les pions sont tous True donc verso au début du jeu
    return pions

#procédure permettant l'affichage du jeu
def affiche_liste(l):
    print('Les pions', end=' ')
    for i in range( len(l)):
        if l[i]:
            temp='V'
        else:
            temp='R'
        print(i+1, ':', temp,sep='' , end=' ')
    print()

#procédure inversant les jetons
def retournement(choix,l):
    for i in range (0, 2):
        if choix[i]!=None:
            l[choix[i]]= not(l[choix[i]])


#Condition True=verso  False=recto, verifie si l'ensemble des pions est recto
def peut_jouer(l): 
    somme = None
    for i in l:
        somme = somme or i
    return somme

#Fonction tour joueur
def joueur(l):
    choix1=None
    choix2=None
    #Vérifier que le premier choix est déja recto ou non
    while choix1==None:
        choix_inter=input("pion à retourner\n")
        if choix_inter.isdigit():
            choix_inter=int(choix_inter)
            if 1<=choix_inter<=len(l):
                if l[choix_inter-1]==True:
                    choix1=choix_inter-1
                else :
                    print("Le pion est déja recto")
            else:
                print("Le pion n'existe pas")
        else:
            print("Veuillez entrer un nombre entre 1 et", len(l))
    #Vérifier si le deuxième jeton est inférieur au premier
    while choix2==None:
        choix_inter=input("second pion à retourner (-1 si pas de pion sélectionné)\n")
        if choix_inter=="-1":
            return (choix1, None) #cas où il n'y a pas de choix 2
        elif choix_inter.isdigit():
            choix_inter=int(choix_inter)
            if 1<=choix_inter<=len(l): 
                if choix_inter-1<choix1:
                    choix2=choix_inter-1
                else :
                    print("Le pion est suppérieur au pion 1")
            else:
                print("Le pion n'existe pas")
        else:
            print("Veuillez entrer -1 ou un nombre entre 1 et", choix1+1)
    return choix1, choix2

#la strat consiste à retourner le plus grand pions et mettre en verso un des pions inférieur (cas où il reste 3pions mais pas que les derniers ou cas où il reste 4 pions, une chance sur deux)
def strat_ordi(l, possibilite):
    choix2=None
    while choix2==None:
        x=randint(0, possibilite[-1])
        choix2=x if x not in possibilite else None
    return possibilite[-1], choix2
    
#choix de l'ordi
def ordi(l):
    if peut_jouer(l):
        print ("\nL'ordi réfléchi ...")
        t.sleep(2)
        possibilite=[i for i in range (len(l)) if l[i]]#liste des pions verso
        if len(possibilite)==2 or len(possibilite)==1 : #L'ordi peut gagner (1 ou 2 pièces restantes)
            return (possibilite[0], possibilite[1]) if len(possibilite)==2 else (possibilite[0], None)
            
        elif len(possibilite)==3 and not(l[0] and l[1] and l[2]): #L'ordi peut faire gagner le joueur donc ne le fait pas 
            return strat_ordi(l, possibilite)
            
        elif len(possibilite)==4: 
            if l[0] and l[1] and l[2] and l[3]: #cas où il reste les 4 derniers pions donc retourne le plus grand pour gagner
                return possibilite[-1], None
            else:#sinon pour ne pas perdre effectue soit la strat soit un -1 en deuxieme coup (une chance sur 2)
                return strat_ordi(l, possibilite) if randint(0, 1)==0 else (choice(possibilite), None)
        #cas ou il n'y a pas d'enjeu (victoire ou défaite), donc joue aléatoirement 
        choix1=choice(possibilite)#choice choisit aléatoirement un élément de la liste des possibilités
        choix2=randint(-1, choix1-1)
        return choix1, choix2 if choix2 !=-1 else None
    return (None, None)#cas où il ne peut pas jouer car le joueur a gagné
        

l=creer_liste(n)
#boucle principale

while peut_jouer(l):
    tour=True#permet de savoir quel joueur a joué en dernier
    affiche_liste(l)
    retournement(joueur(l), l)
    tour=not(tour) if peut_jouer(l) else tour
    affiche_liste(l)
    retournement(ordi(l), l)

#grâce à tour permet de savoir qui a gagné
affiche_liste(l)
if tour :
    print("\nVous avez gagné")
else :
    print("\nVous avez perdu")