import copy
from logging import raiseExceptions

from IPython.core.magic_arguments import argument
from ordered_set import OrderedSet
import sys
import os
# enlever les ordeset pour les mettre en set
class Sa :

     # represente les argument (le graphe)

     """
     Pour chaque ligne, nous supposons qu’il n’y a pas d’espace blanc
     . Tous les arguments doivent être définis avant d’être utilisés dans une ligne d’attaque
     . Enfin, le nom d’un argument peut être n’importe
     quelle séquence de lettres (majuscules ou minuscules), de chiffres ou le symbole de soulignement _,
     à l’exception des mots arg et att qui sont réservés à la définition des lignes.
     """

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

     def sans_conflit(self):
     #aucune argument S  n attaque aucune un autre argument S
        sans_conflits=OrderedSet()
        sans_conflits.add("vide")

        for arg in self.arguments:
             sans_conflits.add(arg)
        print(sans_conflits)

        sans_conflits_sous_ensemble = OrderedSet()
        for attaque in self.attaques:
             ense_compa = self.attaques
             ense_compa.remove(attaque)
             print(ense_compa)
             for compa in ense_compa:
                 if (attaque[0] not in compa[0]) or (attaque[0] not in compa[1]):
                    sans_conflits_sous_ensemble.add(attaque[0])
                 else:
                     if ( attaque[1] not in compa[0] or attaque[1] not in compa[1]):
                         sans_conflits_sous_ensemble.add(attaque[1])
                 #print(sans_conflits_sous_ensemble)

             #if sans_conflits_sous_ensemble is:
             print(sans_conflits_sous_ensemble)
                 #sans_conflits.add(sans_conflits_sous_ensemble)
        print("fin")
        print(sans_conflits)
        #liste_sans_conflis = list(sans_conflits)
        #print(liste_sans_conflis)




                #ne fait pas partie du de l ensemeble


     def full_sans_conflit(self):
         sans_conflits=OrderedSet()
         for arg in self.arguments:
             sans_conflits.add(frozenset({arg}))
         for i in range(self.numero_sommet-1):
            for arg in self.arguments:
                for argum in sans_conflits:
                    nouv_ensemble = frozenset(set(argum) | {arg})
                    if len(nouv_ensemble)>=2:
                        conflit_detecte = False
                        for i in nouv_ensemble:
                            for j in nouv_ensemble:
                                if i != j and ((i, j) in self.attaques or (j, i) in self.attaques):
                                    conflit_detecte = True
                                    break
                            if conflit_detecte:
                                break
                        if not conflit_detecte:
                            sans_conflits.add(nouv_ensemble)
                    else:
                        sans_conflits.add(nouv_ensemble)
         return sans_conflits

     """
     def fonction_caract(self):
        sans_conflits=self.full_sans_conflit()
        for ensemble in sans_conflits:
     """

     """Pour afficher une extension, le format est le suivant :
[arg1,arg2,...,argN]
pour représenter l’ensemble des arguments {arg1,arg2, . . . , argn}. Après avoir affiché la réponse
(YES, NO ou un ensemble d’arguments), le programme affiche une nouvelle ligne."""


     """l_sc=[]
       for i in self.attaques :
       crer des sous liste dans la liste 
       si un argument apparais un seul fois dans les attaques alors l'ensemble vide est dans les sans conflits
       tous les argument sont dans les sans conflits ,pour les ensembles de deux trouver les 
     """
            
           #for i in self.attaques:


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
    print("Muzza")
    print(systme.full_sans_conflit())
    print("Thibhan")
    print(systme.sans_conflit())
except Exception as e:
    print(e)




