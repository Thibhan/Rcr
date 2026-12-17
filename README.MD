# RCR – Projet Argumentation

Projet de **Représentation des connaissances et raisonnement** (RCR) – M1 Informatique, Université Paris Cité, 2024-2025.

**Auteurs :** MOUGAMADOU Muzzammil, PONNAMPALAM Thibhan

## Objectif

Solveur en Python pour les **systèmes d'argumentation abstraits** `F = <A, R>`, où `A` est un ensemble d'arguments et `R ⊆ A×A` l'ensemble des attaques. Le programme calcule les extensions **complètes** et **stables** (via la fonction caractéristique) et décide de l'acceptation crédule ou sceptique d'un argument.

## Contenu du dépôt

| Fichier | Description |
|---|---|
| `Rcr.py` | Solveur : classe `Sa` (système d'argumentation) et `main()` pour la ligne de commande |
| `MOUGAMADOU_PONNAMPALAM.pdf` | Rapport du projet (algorithmes, implémentation, tests) |

## Format du fichier d'entrée

Un fichier `.apx` avec un élément par ligne :

```
arg(A).
arg(B).
att(A,B).
```

- Les noms d'arguments peuvent contenir des lettres, des chiffres et `_`.
- `arg` et `att` sont des mots réservés.
- Toute ligne qui ne respecte pas ce format provoque une erreur.

## Utilisation

```bash
python3 Rcr.py -p MODE -f FICHIER [-a ARGUMENT]
```

- `-p` : mode (voir ci-dessous)
- `-f` : chemin du fichier `.apx`
- `-a` : argument à tester (**obligatoire** pour les modes `DC-*` et `DS-*`)

### Modes

| Mode | Description |
|---|---|
| `SE-CO` | Une extension complète (choisie au hasard) |
| `DC-CO` | L'argument appartient-il à **au moins une** extension complète ? (`YES`/`NO`) |
| `DS-CO` | L'argument appartient-il à **toutes** les extensions complètes ? |
| `SE-ST` | Une extension stable (`NO` s'il n'en existe pas) |
| `DC-ST` | Acceptation crédule pour les extensions stables |
| `DS-ST` | Acceptation sceptique pour les extensions stables |

Modes supplémentaires pour faciliter les tests :

| Mode | Description |
|---|---|
| `SE-CO-ALL` | Toutes les extensions complètes |
| `SE-ST-ALL` | Toutes les extensions stables |
| `ALL` | Extensions complètes, stables et préférées, avec arguments acceptés crédulement et sceptiquement |
| `COMP-ST` | Compare le temps de calcul des extensions stables : méthode classique vs à partir des extensions préférées |
| `COMP-ST-MOY` | Même comparaison, moyennée sur 10 000 exécutions |

### Exemples

```bash
python3 Rcr.py -p SE-CO -f test_af1.apx
python3 Rcr.py -p DC-CO -f test_af1.apx -a B
python3 Rcr.py -p DS-ST -f test_af1.apx -a D
python3 Rcr.py -p ALL -f test_af1.apx
```


## Choix d'implémentation

- Les arguments et les attaques sont stockés dans des `set` ; les extensions sont des `frozenset` pour pouvoir former des ensembles d'ensembles.
- **Extensions complètes** : application de la fonction caractéristique (`fonction_caract`, `f_converg`) à chaque ensemble sans conflit.
- **Extensions stables** : deux méthodes ont été implémentées, une classique (ensembles sans conflit qui attaquent tous les arguments extérieurs) et une à partir des extensions préférées. La méthode **classique** est utilisée par défaut car jugée plus robuste ; la comparaison des temps est détaillée dans le rapport.

## Tests

Le solveur a été testé sur cinq fichiers (`test_af1.apx` à `test_af5.apx`) et ses résultats comparés aux sorties de référence, comme décrit dans le rapport.

## Prérequis

Python 3, sans dépendance externe (modules standard : `os`, `random`, `sys`, `time`).