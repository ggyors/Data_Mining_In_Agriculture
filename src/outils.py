# Fichier local
from src.constantes import dict_changement_mots, mots_pas_interessant # Constantes

def conversion_string_bool(string):
    """
    Cette fonction convertit une chaîne de caractères en booléen

    Args:
        string (str): La chaîne de caractères à convertir

    Returns:
        bool: True si string vaut "True", False sinon
    """
    if string == "True":
        return True
    else:
        return False


def max_dict_compteur_confiance(dictionnaire):
    """
    Cette fonction sert à trouver l'élément (ou les éléments) le plus présent dans un dictionnaire et la confiance correspondante.

    Args:
        dictionnaire (dict): Le dictionnaire à utiliser de la forme {element : nombre d'occurences}

    Returns:
        list: Un tableau de la forme [[elements], confiance]
    """
    valeurs_tries = sorted(dictionnaire.values(), reverse=True) # Les valeurs du dictionnaire dans l'ordre décroissant

    # S'il n'y a pas d'éléments dans le dictionnaire, on retourne un tableau vide
    if len(dictionnaire) == 0:
        return [[],0]

    valeur_max = valeurs_tries[0]
    cles = [k for k, v in dictionnaire.items() if v == valeur_max]

    # Si la clé est "na", on cherche la deuxième clé la plus présente
    if "na" in cles:
        # S'il y a plus d'une clé, on enlève "na"
        if len(cles) > 1:
            cles.remove("na")

        # Sinon, on cherche la deuxième valeur la plus présente
        if len(cles) == 1:
            # S'il y a plus d'une valeur, on prend la deuxième, sinon on renverra "na"
            if len(valeurs_tries) > 1:
                valeur_max = valeurs_tries[1]
                cles = [k for k, v in dictionnaire.items() if v == valeur_max]
    return [cles, valeur_max]


def top_3_dict_compteur(dictionnaire, nombre_lignes):
    """
    Cette fonction sert à trouver les 3 suites d'éléments les plus présents dans un dictionnaire et la confiance correspondante.

    Args:
        dictionnaire (dict): Le dictionnaire à utiliser
        nombre_lignes (int): Le nombre total de lignes pour le calcul de la confiance

    Returns:
        list: Un tableau de la forme [[[elements_1], confiance], ...]
    """
    if len(dictionnaire) == 0:
        return []
    valeurs = set(sorted(dictionnaire.values(), reverse=True)) # Les valeurs différentes du compteur dans l'ordre
    compteur = 0 # Ce compteur permet de prendre le trois plus grandes valeurs
    retour = []
    for valeur in valeurs:
        if compteur == 3:
            return retour
        cles = [k for k, v in dictionnaire.items() if v == valeur]
        confiance = valeur / nombre_lignes
        retour.append([cles, round(confiance, 2)])
    return retour[::-1] # Inversion du tableau


def ajouter_element_dict_compteur(dictionnaire, element):
    """
    Cette fonction permet d'ajouter un element à un dictionnaire compteur.
    Le dictionnaire a pour but de compter le nombre d'occurences de chaque element.
    La fonction gère les cas où element vaut None et les cas où element est une liste.

    Args:
        dictionnaire (dict): Le dictionnaire compteur
        element (str): L'élément à rajouter
    """
    if element is None:
        return
    if type(element) == list:
        for i in element:
            ajouter_element_dict_compteur(dictionnaire, i)
    elif element in dictionnaire:
        dictionnaire[element] += 1
    else:
        dictionnaire[element] = 1


def dict_to_tab(dictionnaire, tableau):
    """
    Cette fonction permet de remplir le tableau un tableau d'index à partir d'un dictionnaire trié correspondant à un cluster.

    Args:
        dictionnaire (dict): Le dictionnaire trié à utiliser
        tableau (list): Le tableau à remplir
    """
    for cle in dictionnaire:
        tableau.append(int(cle))


def trouver_valeurs_distinctes(tab, saison=False):
    """
    Cette fonction permet de savoir combien il y a de valeurs distinctes dans un tableau (None ne compte pas).

    Args:
        tab (list): Le tableau à utiliser
        saison (bool): Indique si on traite les saisons et que l'on doit donc les séparer

    Returns:
        list: Un tableau de la forme [nombre de valeurs distinctes, tableau des valeurs distinctes]
    """
    res = 0
    tab_memoire = []

    # Si c'est une saison, on sépare les saisons (exemple : 'automne hiver' -> 'automne', 'hiver')
    if saison:
        for element in tab: # Pour chaque élément, on prend tous les mois et on les sépare
            if element is not None:
                # Pour chaque saison, on les ajoute s'ils ne sont pas déjà dans le tableau et s'ils ne sont pas "na"
                for saison in element.split(" "):
                    if saison not in tab_memoire:
                        res += 1
                        tab_memoire.append(saison)

    else:
        # Pour chaque élément du tableau, on les ajoute s'ils ne sont pas déjà dans le tableau et s'ils ne sont pas "na"
        for element in tab:
            if element is not None and element not in tab_memoire:
                res += 1
                tab_memoire.append(element)
    return [res, tab_memoire]


def combine_hex_values(d):
    """
    Cette fonction prend en entrée un dictionnaire de la forme {couleur : coefficient}.

    Args:
        d (dict): Le dictionnaire à utiliser

    Returns:
        str: La couleur moyenne pondérée par les coefficients
    """
    d_items = sorted(d.items())
    poids_total = sum(d.values())
    rouge = int(sum([int(k[:2], 16) * v for k, v in d_items]) / poids_total)
    vert = int(sum([int(k[2:4], 16) * v for k, v in d_items]) / poids_total)
    bleu = int(sum([int(k[4:6], 16) * v for k, v in d_items]) / poids_total)
    zpad = lambda x: x if len(x) == 2 else '0' + x
    return zpad(hex(rouge)[2:]) + zpad(hex(vert)[2:]) + zpad(hex(bleu)[2:])


def color_to_hexa(color):
    """
    Cette fonction transforme une couleur d'openpyxl en équivalent hexadécimal.

    Args:
        color (str): La couleur d'openpyxl

    Returns:
        str: La couleur hexadécimale
    """
    # On enlève 'FF'
    color = color[2:]
    return color


def hexa_to_color(hexa):
    """
    Cette fonction transforme une couleur hexadécimale en équivalent openpyxl.

    Args:
        hexa (str): La couleur hexadécimale

    Returns:
        str: La couleur d'openpyxl
    """
    # On ajoute 'FF' au début
    hexa = 'FF' + hexa
    # On enlève les minuscules
    hexa = hexa.upper()
    return hexa


def transformer_en_motif_unitaire(clusters):
    """
    Cette fonction transforme un tableau de clusters de n dimensions remplit de float allant de 0 à 1 en un tableau de
    clusters de n dimensions remplit d'entier valant 0 ou 1. (x > 0.5 => 1, x < 0.5 => 0)

    Args:
        clusters (list): Le tableau de clusters de n dimensions remplit de float allant de 0 à 1

    Returns:
        list: Le tableau de clusters de n dimensions remplit d'entier valant 0 ou 1
    """
    for largeur in range(len(clusters)):
        for longueur in range(len(clusters[0])):
            if clusters[largeur, longueur] < 0.5:
                clusters[largeur, longueur] = 0
            else:
                clusters[largeur, longueur] = 1
    return clusters


def ajouter_mot_tab(tab_mots, mot):
    """
    Cette fonction permet d'ajouter un mot à un tableau de mots.
    On vérifie que ce mot est intéressant et bien formé.

    Args:
        tab_mots (list): Le tableau de mots
        mot (str): Le mot à ajouter

    Returns:
        list: Le tableau de mots
    """
    if mot not in mots_pas_interessant and not mot.isdigit():
        if mot not in dict_changement_mots:
            tab_mots.append(mot)
        else:
            mots = dict_changement_mots[mot].split(' ')
            for mot_change in mots:
                tab_mots.append(mot_change)
    return tab_mots

def ajouter_mot_dict_compteur(dict_mots, mot):
    """
    Cette fonction permet d'ajouter un mot à un dictionnaire compteur.
    On vérifie que ce mot est intéressant et bien formé.

    Args:
        dict_mots (dict): Le dictionnaire compteur des mots
        mot (str): Le mot à ajouter

    Returns:
        dict: Le dictionnaire compteur des mots
    """
    if mot not in mots_pas_interessant and not mot.isdigit():
        if mot not in dict_changement_mots:
            ajouter_element_dict_compteur(dict_mots, mot)
        else:
            mots = dict_changement_mots[mot].split(' ')
            for mot_change in mots:
                ajouter_element_dict_compteur(dict_mots, mot_change)
    return dict_mots