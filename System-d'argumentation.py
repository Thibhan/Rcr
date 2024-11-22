
class Sa :

     # reprensete les argument (le graphe)

          def __init__(self):
              self.numero_sommet=0
              self.ensemeble=[]
              self.arrete= []
     #represente les arguments (les somment du graphe
          def arg(self,lettre):
              self.numero_sommet=self.numero_sommet+1
              self.ensemeble.append(lettre)

     # represente les attaques (les aretes du graphe)
          def att(self,sommet_a,sommet_b):
                attaque = {}
                attaque[sommet_a]=sommet_b
                self.arrete.append(attaque)
     # les sans conflit  SE-CO
      #   def SE-CO(self):

     # extension admessible
     # extension  complete
     # extension stable

systme=Sa()
a="a"
b="b"
c="c"
d="d"
systme.arg(a)
systme.arg(b)
systme.arg(c)
systme.arg(d)
systme.att(a,b)
systme.att(b,c)
systme.att(c,d)
print(systme.ensemeble)
print(systme.arrete)
