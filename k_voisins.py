"""
k-voisins-squelette.py

Created on : 2019-11
Revised on : 2026-11-02

@author: gouarder

Squelette du code recherche des k plus proches voisins, projet Introduction à Python M1 MIBD

"""

import numpy as np
import matplotlib.pyplot as plt
import random as rd
from math import sqrt


def distance (a, b):
    """Calcule la distance euclidienne (espace à deux dimensions) entre deux points.

     Un point est représenté par un couple de valeurs flottantes.

    Args:
        a ((float, float)): point a
        b ((float, float)): point b

    Returns:
         distance (float): distance entre a et b
    
    """

    d = sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2)
    return (d)


def affiche(x, a, n , k_voisins):
    """Affichage en deux dimensions d'un point x et d'un nuage de points à partir d'une liste a de n points.

    Un point est représenté par un couple de valeurs flottantes.
    x et ses voisins sont en bleu, les autres points sont en gris.
    Exemple d'utilisation de la librairie matplotlib.

    Args:
        x ((float, float)): point à afficher
        a (list): ensemble de points
        n (int): nombre de points de a
        k_voisins (list): k plus proches voisins de x
    
    """
    
# Création des deux tableaux (axe x et y) pour affichage des points de a (tableaux numpy)
    ax = np.array([a[i][0] for i in range(n)])
    ay = np.array([a[i][1] for i in range(n)])

# Création des deux tableaux (axe x et y) pour affichage des points de k_voisins (tableaux numpy)
    vx = np.array([p[0] for p in k_voisins])
    vy = np.array([p[1] for p in k_voisins])
        
# Initialisation des propriétés de l'affichage
    plt.figure()
    plt.title("Recherche des k plus proches voisins")
    plt.xlabel("x")
    plt.ylabel("y")
    
# Affichage
    plt.scatter(ax, ay, color="gray")
    plt.scatter(vx, vy, color="blue")
    plt.scatter(x[0], x[1], color="blue", marker="x", s=150)
    plt.show()

def cherche_k_voisins(k, x, a, n):
    """Recherche des k plus proches voisins d'un élément x, dans un ensemble a de n éléments.

    a est une liste.
    n et k sont des entiers tels que : 1 <= k < n.
    On considère que chaque élément représente un point d'un espace euclidien à deux dimensions.
    Un point est représenté par un couple de valeurs flottantes.

    Args:
        k (int): nombre de voisins de x
        x ((float, float)): point dont on cherche les voisins
        a (list): ensemble de points
        n (int): nombre de points de a

    Returns:
         cherche_k_voisins (list): ensemble des k plus proches voisins de x

    """
    
# pour i allant de 1 à k
#     mettre le point A[i] dans proches_voisins
# fin pour
    proches_voisins = []
    for i in range(k): # attention début à 0
        proches_voisins.append(a[i])

# pour i allant de k+1 à n
#     si la distance entre A[i] et x est inférieure à la distance d'un des points de proches_voisins à x
#         supprimer de proches_voisins le point le plus éloigné de x
#         mettre dans proches_voisins le point A[i]
#     fin si
# fin pour
    for i in range(k, n):
        indice_max = 0
        for j in range(1, k):
            if distance(proches_voisins[j], x) > distance(proches_voisins[indice_max], x):
                indice_max = j
        if distance(a[i], x) < distance(proches_voisins[indice_max], x):
            proches_voisins[indice_max] = a[i]
            
# proches_voisins contient les k plus proches voisins de x, le résultat est retourné
    return (proches_voisins)

###
# Programme principal
if __name__ == "__main__":

    # Création des données
    n = 200
    a = []
    for i in range(n):
        a.append((rd.random(), rd.random()))
    x = (rd.random(), rd.random())
    k = 10

    # Recherche des k plus proches voisins de x dans a
    voisins = cherche_k_voisins(k, x, a, n)

    # Affichage des k plus proches voisins    
    affiche(x, a, n, voisins)
