"""
k_voisins_L2.py

Livrable 2 : recherche des k plus proches voisins, méthode améliorée
(pré-traitement par tri fusion + recherche autour de x). Projet Introduction à Python M1 MIBD.

Aucune fonction de haut niveau (sort, sorted, max, min, bisect, heapq...) : tri fusion,
dichotomie et recherche du maximum sont programmés avec des algorithmes de base.

Utilisation :
    import k_voisins_L2 as l2
    a_trie, xs = l2.pretraitement(a)                      # une seule fois
    voisins = l2.cherche_k_voisins_trie(k, x, a_trie, xs)  # pour chaque recherche

Les points sont des tuples dont les deux premières valeurs sont les coordonnées (x, y) ;
d'autres valeurs peuvent suivre (par exemple la classe du point) : elles sont conservées.

Le fichier k_voisins.py (livrable 1) doit être dans le même répertoire.
"""

from math import inf

import k_voisins as l1


def tri_fusion(points):
    """Tri fusion : trie une liste de points par abscisse croissante (algorithme de base, O(n log n)).

    Args:
        points (list): liste de points (tuples de deux flottants)

    Returns:
        list: nouvelle liste des mêmes points, triée selon la première coordonnée
    """
    n = len(points)
    if n <= 1:
        return points
    milieu = n // 2
    gauche = tri_fusion(points[:milieu])
    droite = tri_fusion(points[milieu:])

    # fusion des deux moitiés triées
    resultat = []
    i = 0
    j = 0
    while i < len(gauche) and j < len(droite):
        if gauche[i][0] <= droite[j][0]:
            resultat.append(gauche[i])
            i += 1
        else:
            resultat.append(droite[j])
            j += 1
    while i < len(gauche):
        resultat.append(gauche[i])
        i += 1
    while j < len(droite):
        resultat.append(droite[j])
        j += 1
    return resultat


def dichotomie(xs, valeur):
    """Recherche dichotomique dans une liste triée.

    Returns:
        int: premier indice i tel que xs[i] >= valeur (len(xs) si aucun)
    """
    bas = 0
    haut = len(xs)
    while bas < haut:
        milieu = (bas + haut) // 2
        if xs[milieu] < valeur:
            bas = milieu + 1
        else:
            haut = milieu
    return bas


def pretraitement(a):
    """Pré-traitement : trie les points selon leur abscisse.

    Args:
        a (list): ensemble de points (tuples de deux flottants)

    Returns:
        (list, list): les points triés par abscisse, et la liste de leurs abscisses
    """
    a_trie = tri_fusion(a)
    xs = [p[0] for p in a_trie]         # abscisses triées (pour la dichotomie)
    return a_trie, xs


def cherche_k_voisins_trie(k, x, a_trie, xs):
    """Recherche des k plus proches voisins de x dans un ensemble déjà pré-traité.

    Args:
        k (int): nombre de voisins (1 <= k <= nombre de points)
        x ((float, float)): point dont on cherche les voisins
        a_trie (list): points triés par abscisse (résultat de pretraitement)
        xs (list): abscisses triées (résultat de pretraitement)

    Returns:
        list: les k plus proches voisins de x
    """
    n = len(a_trie)
    droite = dichotomie(xs, x[0])       # premier point d'abscisse >= x[0]
    gauche = droite - 1                 # dernier point d'abscisse < x[0]
    voisins = []                        # points retenus
    dist = []                           # leurs distances à x
    imax = 0                            # indice du plus éloigné des points retenus

    while gauche >= 0 or droite < n:
        # écart d'abscisse à gauche et à droite (inf s'il n'y a plus de point de ce côté)
        ecart_g = x[0] - xs[gauche] if gauche >= 0 else inf
        ecart_d = xs[droite] - x[0] if droite < n else inf

        # on prend le côté dont l'abscisse est la plus proche de x
        if ecart_g <= ecart_d:
            i = gauche
            ecart = ecart_g
            gauche -= 1
        else:
            i = droite
            ecart = ecart_d
            droite += 1

        # arrêt : les k voisins sont connus et tous les points restants sont trop loin en abscisse
        if len(voisins) == k and ecart >= dist[imax]:
            break

        d = l1.distance(a_trie[i], x)
        if len(voisins) < k:
            voisins.append(a_trie[i])
            dist.append(d)
            if d > dist[imax]:
                imax = len(dist) - 1
        elif d < dist[imax]:
            voisins[imax] = a_trie[i]   # remplace le plus éloigné
            dist[imax] = d
            imax = 0                    # nouveau plus éloigné : recherche du maximum par une boucle
            for j in range(1, k):
                if dist[j] > dist[imax]:
                    imax = j

    return voisins
