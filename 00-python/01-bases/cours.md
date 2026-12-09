# Séance 0.1 : les bases de Python

Durée : environ 30 minutes. Lis ce cours, puis complète `exercices.py`.

## 1. Listes et dictionnaires

Une **liste** est une suite ordonnée et modifiable de valeurs. Un **dictionnaire** associe des clés à des valeurs.

```python
notes = [12, 15, 9]
notes.append(17)          # [12, 15, 9, 17]
notes[0]                  # 12 (les indices commencent à 0)
notes[-1]                 # 17 (le dernier élément)
notes[1:3]                # [15, 9] (tranche : de l'indice 1 inclus à 3 exclu)

eleve = {"nom": "Ada", "age": 17}
eleve["age"] += 1
"nom" in eleve            # True
```

En deep learning, un vecteur se représente naturellement par une liste de nombres, et une matrice par une liste de listes :

```python
u = [1.0, 2.0, 3.0]
M = [[1, 0],
     [0, 1]]
M[0][1]                   # ligne 0, colonne 1 -> 0
```

## 2. Boucles

```python
for n in notes:
    print(n)

for i, n in enumerate(notes):      # l'indice et la valeur
    print(i, n)

for cle, val in eleve.items():
    print(cle, val)

for a, b in zip([1, 2, 3], [4, 5, 6]):   # deux listes en parallèle
    print(a * b)                         # 4, 10, 18
```

`zip` sera ton meilleur ami pour les opérations terme à terme entre vecteurs.

## 3. Fonctions

```python
def moyenne(valeurs, arrondi=2):
    """Renvoie la moyenne des valeurs, arrondie."""
    return round(sum(valeurs) / len(valeurs), arrondi)

moyenne([12, 15, 9])          # 12.0
moyenne([1, 2], arrondi=0)    # 2.0
```

`arrondi=2` est un **paramètre par défaut** : on peut l'omettre.

## 4. Compréhensions de listes

Une façon compacte de construire une liste, très utilisée en ML :

```python
carres = [x**2 for x in range(5)]             # [0, 1, 4, 9, 16]
pairs = [x for x in range(10) if x % 2 == 0]  # [0, 2, 4, 6, 8]
doubles = [2 * x for x in u]                  # multiplier un vecteur par 2
```

On peut les imbriquer pour construire une matrice :

```python
zeros = [[0 for j in range(3)] for i in range(2)]   # 2 lignes, 3 colonnes
```

## 5. Piège : les références

```python
a = [1, 2]
b = a
b.append(3)
print(a)    # [1, 2, 3] !
```

`b = a` ne copie pas la liste : `a` et `b` désignent le **même objet**. Pour une vraie copie : `b = a.copy()` ou `b = list(a)`. Pour une liste de listes, il faut `copy.deepcopy(a)`.

Ce point reviendra avec NumPy, où beaucoup d'opérations renvoient des « vues » sur les mêmes données.

## Pour aller plus loin

Tu viens de voir sans le dire les objets de base de l'algèbre linéaire : vecteurs (listes), matrices (listes de listes), addition et multiplication par un nombre. Les exercices te font coder le produit scalaire et la norme, deux notions centrales de l'étape 1.
