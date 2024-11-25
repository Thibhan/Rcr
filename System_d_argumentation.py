from logging import raiseExceptions

from IPython.core.magic_arguments import argument
from ordered_set import OrderedSet
import sys
import os
class Sa :

     # represente les argument (le graphe)

     """
     Pour chaque ligne, nous supposons qu’il n’y a pas d’espace blanc
     . Tous les arguments doivent être définis avant d’être utilisés dans une ligne d’attaque
     . Enfin, le nom d’un argument peut être n’importe
     quelle séquence de lettres (majuscules ou minuscules), de chiffres ou le symbole de soulignement _,
     à l’exception des mots arg et att qui sont réservés à la définition des lignes."""

     def __init__(self):
        self.numero_sommet=0
        self.arguments=OrderedSet()
        self.attaques=OrderedSet()

     def condition_lettre(self,lettre):
        """condition pour les intialiation des arg """
        symbol_autorise="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_"
        if lettre =="arg" or lettre =="att" :
        #mot reservé
           raise Exception("les mots reservé ","arg" ,"et", "att","ne pas etre pris en arg vous ne pas mettre :",lettre)
        for i in  lettre:
            if i not in symbol_autorise:
            # verification de lettres
               raise Exception("La condition nécessaire pour définir un arg ont mal effectué vous ne pas mettre : ",lettre)


     # represente les arguments (les somment du graphe)
     def arg(self,lettre):
        self.condition_lettre(lettre)
        if lettre not in self.arguments:
            self.numero_sommet=self.numero_sommet+1
        self.arguments.add(lettre)



     # represente les attaques (les aretes du graphe)
     def att(self,sommet_a,sommet_b):
        if sommet_a not in self.arguments:
            raise Exception(f"L'argument {sommet_a} n'a pas été défini.")
        if sommet_b not in self.arguments:
            raise Exception(f"L'argument {sommet_b} n'a pas été défini.")
        attaque = (sommet_a,sommet_b)
        self.attaques.add(attaque)


     def charger_fichier(self, chemin_fichier):
        if not os.path.exists(chemin_fichier):
            raise FileNotFoundError(f"Le fichier '{chemin_fichier}' n'existe pas.")
        with open(chemin_fichier, "r") as fichier:
            for ligne in fichier:
                ligne = ligne.strip()
                if ligne.startswith("arg(") and ligne.endswith(")"):
                    arg = ligne[4:-1]
                    self.arg(arg)
                elif ligne.startswith("att(") and ligne.endswith(")"):
                    sommet_a, sommet_b = ligne[4:-1].split(",")
                    self.att(sommet_a.strip(), sommet_b.strip())
                else:
                    raise Exception(f"Format invalide dans la ligne : {ligne}")

     # SE-XX def à  faire

     #def sans_conflit(self):


     #def Some_Extension(self,condition):

     #  SE-Co extension complete
     #  SE-ST

     # extension admessible
     # extension  complete
     # extension stable
     #fichier texte sous forme exemple arg(a) ,att(a,b)

     # script de lancement
     #if __name__

systme=Sa()
a="a"
b="b"
c="c"
d="d"
#f ="Z(" pout test reusiie
#r ="att" pour test reusiie

try :
    systme.arg(a)
    systme.arg(b)
    systme.arg(c)
    systme.arg(d)
    systme.arg(a)
    systme.att(a,b)
    systme.att(b,c)
    systme.att(c,d)
    systme.att(d,c)
    print(systme.arguments)
    print(systme.attaques)
    print(systme.numero_sommet)
except Exception as e:
    print(e)




