"""Séance 0.1 : exercices sur les bases de Python.

Complète chaque fonction, puis lance :  python exercices.py
Les vérifications en bas du fichier te disent ce qui est juste.
"""
import math


# Exercice 1
# Renvoie le produit scalaire de u et v : u[0]*v[0] + u[1]*v[1] + ...
# Contrainte : une seule ligne, avec zip et sum.
def produit_scalaire(u, v):
    pass


# Exercice 2
# Renvoie la norme de u : la racine carrée de la somme des carrés.
# Indice : math.sqrt, et tu peux réutiliser produit_scalaire.
def norme(u):
    pass


# Exercice 3
# Renvoie la liste des sommes terme à terme : [u[0]+v[0], u[1]+v[1], ...]
# Contrainte : une compréhension de liste.
def additionner(u, v):
    pass


# Exercice 4
# Renvoie la matrice identité n x n sous forme de liste de listes
# (des 1 sur la diagonale, des 0 ailleurs).
# Contrainte : une compréhension imbriquée.
def identite(n):
    pass


# Exercice 5
# Renvoie une copie de la matrice M (liste de listes) telle que modifier
# la copie ne modifie PAS M. Sans importer copy.
def copier_matrice(M):
    pass


# Question bonus (réponds dans ce commentaire) :
# Pourquoi `b = a` puis `b.append(1)` modifie-t-il aussi `a` ?
# Pourquoi `a.copy()` ne suffit-il pas pour une liste de listes ?
# Ta réponse :
#


# ---------------------------------------------------------------------------
# Vérifications : ne pas modifier en dessous de cette ligne
# ---------------------------------------------------------------------------
def _verifier(nom, obtenu, attendu):
    ok = obtenu == attendu if not isinstance(attendu, float) else (
        obtenu is not None and math.isclose(obtenu, attendu))
    print(f"{'OK  ' if ok else 'FAUX'} {nom} -> obtenu {obtenu!r}, attendu {attendu!r}")
    return ok


if __name__ == "__main__":
    resultats = [
        _verifier("produit_scalaire([1,2,3],[4,5,6])", produit_scalaire([1, 2, 3], [4, 5, 6]), 32),
        _verifier("produit_scalaire([1,0],[0,1])", produit_scalaire([1, 0], [0, 1]), 0),
        _verifier("norme([3,4])", norme([3, 4]), 5.0),
        _verifier("norme([1,1,1,1])", norme([1, 1, 1, 1]), 2.0),
        _verifier("additionner([1,2],[10,20])", additionner([1, 2], [10, 20]), [11, 22]),
        _verifier("identite(3)", identite(3), [[1, 0, 0], [0, 1, 0], [0, 0, 1]]),
    ]
    M = [[1, 2], [3, 4]]
    C = copier_matrice(M)
    if C is not None:
        C[0][0] = 99
    resultats.append(_verifier("copier_matrice ne modifie pas M", M, [[1, 2], [3, 4]]))
    resultats.append(_verifier("copier_matrice renvoie une copie", C, [[99, 2], [3, 4]]))
    print(f"\n{sum(resultats)}/{len(resultats)} vérifications réussies")
