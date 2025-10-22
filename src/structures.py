# Librairies
import numpy as np # Importation de numpy pour tab_binaire_itineraires
from math import dist  # Distance euclidienne
# Fichiers locaux
from src.constantes import * # Importation des constantes
import src.variables as var # Importation des variables globales


# Tableau contenant les itinéraires de la culture actuelle
tab_couleurs_itineraires = [] # [[couleurs de la premiere ligne, [num des colonnes avec un +], ...]
dict_coordonnees_plus = {} # {"numéro de la ligne" : [num des semaines avec un +], ...}

# Tableaux contenant les caractéristiques des itinéraires de la culture actuelle
tab_source_sources = [] # [source de la première ligne, ...]
tab_intitule_itk_sources = [] # [itinéraire de la première ligne, ...]
tab_mode_de_culture_sources = [] # [mode de culture de la premiere ligne, ...]
tab_region_sources = [] # [région de la premiere ligne, ...]
tab_saison_sources = [] # [saison de la premiere ligne, ...]
tab_systeme_agricole_sources = [] # [système agricole de la premiere ligne, ...]

# Tableaux contenant les caractéristiques des motifs de la culture actuelle
tab_source_motifs = [] # [source de la première ligne, ...]
tab_intitule_itk_motifs = [] # [itinéraire de la première ligne, ...]
tab_mode_de_culture_motifs = [] # [mode de culture de la premiere ligne, ...]
tab_region_motifs = [] # [région de la premiere ligne, ...]
tab_saison_motifs = [] # [saison de la premiere ligne, ...]
tab_systeme_agricole_motifs = [] # [système agricole de la premiere ligne, ...]

liste_mode_de_culture = []
liste_systeme_agricole = []
liste_region = []
liste_saison = []


def creer_tab_couleurs_et_plus():
    """
    Cette fonction remplit tab_couleurs_itineraire et dictionnaire_coordonnees_plus.
    Format de tab_couleurs_itineraires : [[couleurs de la premiere ligne, [num des colonnes avec un +], ...]
    S'il y a un + dans la ligne, on ajoute le numéro de la ligne dans le tableau présent dans la case numéro 52.
    """
    global tab_couleurs_itineraires, dict_coordonnees_plus
    tab_couleurs_itineraires = []
    for ligne in range(var.ligne_debut_culture_actuelle, var.ligne_fin_culture_actuelle + 1):  # Parcours des lignes de la culture
        tab_couleur_pour_une_ligne = []    # Initialisation tableau représentant l'itinéraire d'une source
        for colonne in range(num_colonne_debut_itineraires_in, num_colonne_debut_itineraires_in + 52):  # Parcours des colonnes
            # Attribution d'une cellule
            cell = var.feuille_in.cell(ligne, colonne)
            couleur = cell.fill.start_color.index
            if couleur == vide_lecture:
                tab_couleur_pour_une_ligne.append(None)
            elif couleur == s2 or couleur == s3:
                tab_couleur_pour_une_ligne.append(s)
            elif couleur in [s, p, c, pc, sp, sc, spc]:
                tab_couleur_pour_une_ligne.append(couleur)
            else:
                # Message d'erreur si la couleur n'est pas reconnue
                print("Erreur : couleur non reconnue")
                print("index : " + couleur)
                print("ligne : " + str(ligne))
                print("colonne : " + str(colonne))
            if cell.value == "+":
                if ligne not in dict_coordonnees_plus:
                    dict_coordonnees_plus[ligne] = [colonne - num_colonne_debut_itineraires_in + 1]
                else:
                    dict_coordonnees_plus[ligne].append(colonne - num_colonne_debut_itineraires_in + 1)
        tab_couleurs_itineraires.append(tab_couleur_pour_une_ligne)


def creer_tab_caracteristique(colonne_correspondante):
    """
    Cette fonction permet de remplir un tableau de caractéristiques pour une culture.

    Args:
        colonne_correspondante (int): La colonne dans excel_in qui correspond à la caractéristique

    Returns:
        list: Le tableau de caractéristiques
    """
    tab = []
    for ligne in range(var.ligne_debut_culture_actuelle, var.ligne_fin_culture_actuelle + 1):  # Parcours des lignes de la culture
        tab.append(var.feuille_in.cell(ligne, colonne_correspondante).value)
    return tab


def creer_tab_caracteristique_systeme_agricole(colonne_correspondante):
    """
    Cette fonction permet de remplir un tableau de caractéristiques pour une culture.

    Args:
        colonne_correspondante (int): La colonne dans excel_in qui correspond à la caractéristique

    Returns:
        list: Le tableau de caractéristiques
    """
    tab = []
    for ligne in range(var.ligne_debut_culture_actuelle, var.ligne_fin_culture_actuelle + 1):  # Parcours des lignes de la culture
        valeur = var.feuille_in.cell(ligne, colonne_correspondante).value
        if valeur == "bio":
            tab.append("bio")
        else:
            tab.append("non bio")
    return tab


def creer_tab_binaire_itineraire():
    """
    Cette fonction permet de créer tab_binaire_itineraire en utilisant tab_couleurs_itineraires et dictionnaire_coordonnees_plus.
    tab_binaire_itineraires est composé de cette façon : (0 = non, 1 = oui)
    De 0 à 52, semer.
    De 53 à 104, planter.
    De 105 à 156, cueillir.
    De 157 à 208, cueillir l'année d'après.
    Chaque tableau dans donnees_culture_binaire correspond à une source de données (une ligne dans le fichier excel).

    Returns:
        list: Le tableau binaire de l'itinéraire*
    """
    # Le tableau est composé de cette façon : (0 = non, 1 = oui)
    # De 0 à 52, semer
    # De 53 à 104, planter
    # De 105 à 156, cueillir
    # De 157 à 208, cueillir l'année d'après
    # Mode de culture (1 colonne par mode de culture)
    # Système agricole (1 colonne par système agricole)
    # Région (1 colonne par région)
    # Saison (1 colonne par saison)
    # Chaque tableau dans tab_binaire_itineraire correspond à une source de données (une ligne dans le fichier excel)
    taille = 52 * 4 + var.nb_mode_de_culture + var.nb_systeme_agricole + var.nb_region + var.nb_saison
    tab_binaire_itineraire = np.empty((0, taille), int)

    compteur_ligne = 0 # Compteur pour savoir quel est le numéro de la ligne dans tab_couleurs_itineraires
    for ligne in range(var.ligne_debut_culture_actuelle, var.ligne_fin_culture_actuelle + 1):  # Parcours des lignes de la culture
        tab = taille * [0]  # Tableau de données de la ligne
        compteur_colonne = 0 # Compteur pour savoir quelle case de tab il faut remplir
        for couleur in tab_couleurs_itineraires[compteur_ligne]:  # Ajout des couleurs
            # Si c'est une couleur
            if couleur is not None:
                if couleur == s:  # S
                    tab[compteur_colonne] = 1
                elif couleur == sp:  # SP
                    tab[compteur_colonne] = 1
                    tab[compteur_colonne + 52] = 1
                elif couleur == p:  # P
                    tab[compteur_colonne + 52] = 1
                elif couleur == pc:  # PC
                    tab[compteur_colonne + 52] = 1
                    tab[compteur_colonne + 52 * 2] = 1
                elif couleur == c:  # C
                    tab[compteur_colonne + 52 * 2] = 1
                elif couleur == sc:  # SC
                    tab[compteur_colonne] = 1
                    tab[compteur_colonne + 52 * 2] = 1
            compteur_colonne += 1
        if ligne in dict_coordonnees_plus:  # Ajout des "+"
            for colonne in dict_coordonnees_plus[ligne]:
                tab[colonne - num_colonne_debut_itineraires_in + 52 * 3] = 1
        if tab_mode_de_culture_sources[compteur_ligne] is not None:
            tab[52 * 4 + liste_mode_de_culture.index(tab_mode_de_culture_sources[compteur_ligne])] = 1
        if tab_systeme_agricole_sources[compteur_ligne] is not None:
            tab[52 * 4 + var.nb_mode_de_culture + liste_systeme_agricole.index(tab_systeme_agricole_sources[compteur_ligne])] = 1
        if tab_region_sources[compteur_ligne] is not None:
            tab[52 * 4 + var.nb_mode_de_culture + var.nb_systeme_agricole + liste_region.index(tab_region_sources[compteur_ligne])] = 1
        if tab_saison_sources[compteur_ligne] is not None:
            saisons = tab_saison_sources[compteur_ligne].split(" ")
            for saison in saisons:
                tab[52 * 4 + var.nb_mode_de_culture + var.nb_systeme_agricole + var.nb_region + liste_saison.index(saison)] = 1

        compteur_ligne += 1
        tab_binaire_itineraire = np.append(tab_binaire_itineraire, [tab], axis=0)  # Ajout de tab dans donnees_culture_binaire*

    return tab_binaire_itineraire


def creer_dict_distances(num_cluster, data_sortie_acp, kmeans):
    """
    Cette fonction permet de créer dict_distance.
    Format du dictionnaire : Clé = numéro de ligne, valeur = distance par rapport au centre du cluster.

    Args:
        num_cluster (int): Le numéro du cluster
        data_sortie_acp (numpy.ndarray): Les données de sortie de l'ACP
        kmeans (sklearn.cluster.k_means): Le kmeans

    Returns:
        dict: Le dictionnaire des distances
    """
    dict_distance = {}
    # Parcours des lignes
    for j in range(var.ligne_debut_culture_actuelle, var.ligne_fin_culture_actuelle + 1):
        cluster = kmeans.labels_[j - var.ligne_debut_culture_actuelle]  # Cluster de la ligne j
        if cluster == num_cluster:
            point_courant = (data_sortie_acp[j - var.ligne_debut_culture_actuelle][0], data_sortie_acp[j - var.ligne_debut_culture_actuelle][1])
            centre = kmeans.cluster_centers_[cluster]
            dict_distance[j] = dist(point_courant, centre)

    # Tri du dictionnaire par ordre croissant de distance
    dict_distance = dict(sorted(dict_distance.items(), key=lambda item: item[1]))
    return dict_distance


def creer_dict_motif(tab_items):
    """
    Cette fonction permet de créer dictionnaire_semaines_et_actions.

    Args:
        tab_items (list): Tableau contenant l'itemset à afficher sur la ligne actuelle. (exemple : ['s23', 'c23', 'c37', '37', 'c38'])

    Returns:
        dict: Dictionnaire contenant les semaines et les actions associées
    """
    dict_semaines_et_actions = {}
    for item in tab_items:
        action = item[0]  # Première lettre de l'item
        # On vérifie que ce n'est pas une caractéristique
        if action != "C":
            semaine = int(item[1:])  # Semaine de l'item
            if action == "+":
                if action not in dict_semaines_et_actions:
                    dict_semaines_et_actions[action] = [semaine]
                else:
                    dict_semaines_et_actions[action].append(semaine)
            else:
                if semaine not in dict_semaines_et_actions:
                    dict_semaines_et_actions[semaine] = action
                else:
                    dict_semaines_et_actions[semaine] += action
        else:
            caracteristique = item[1:]
            if "C" not in dict_semaines_et_actions:
                dict_semaines_et_actions["C"] = [caracteristique]
            else:
                dict_semaines_et_actions["C"].append(caracteristique)
    return dict_semaines_et_actions


def creer_liste_itemsets():
    """
    Cette fonction permet de créer le tableau liste_itemsets qui contient tous les itemsets de la culture.
    Format de liste_itemsets : [[s23, s24, s25], [c2, c3], [p50]] (exemple)

    Returns:
        list: La liste des itemsets
    """
    liste_itemsets = []

    # Traitement des caractéristiques
    var.nb_mode_de_culture = 0
    var.nb_systeme_agricole = 0
    var.nb_region = 0
    var.nb_saison = 0

    global liste_mode_de_culture, liste_systeme_agricole, liste_region, liste_saison
    liste_mode_de_culture = []
    liste_systeme_agricole = []
    liste_region = []
    liste_saison = []

    compteur_ligne = 0 # Compteur de la ligne actuelle pour pouvoir indiquer à quelle ligne on ne trouve pas la couleur
    for ligne in tab_couleurs_itineraires:
        itemset = [] # Itemset en cours de création pour cette ligne
        compteur_semaine = 1 # Compteur pour savoir quelle semaine on est

        # Ajout des couleurs
        for couleur in ligne:
            if couleur is not None:
                tab_item = creer_items_couleur(couleur, str(compteur_semaine))
                for item in tab_item:
                    itemset.append(item)
            compteur_semaine += 1

        # Ajout des "+"
        if (var.ligne_debut_culture_actuelle + compteur_ligne) in dict_coordonnees_plus:
            for semaine in dict_coordonnees_plus[var.ligne_debut_culture_actuelle + compteur_ligne]:
                itemset.append("+" + str(semaine)) # Item correspondant à un +

        # Ajout des caractéristiques
        region = tab_region_sources[compteur_ligne]
        if region is not None:
            itemset.append("Creg_" + region)
            # Le C indique que c'est une caractéristique
            # reg indique que c'est une région
            if region not in liste_region:
                liste_region.append(region)
                var.nb_region += 1

        saison = tab_saison_sources[compteur_ligne]
        if saison is not None:
            itemset.append("Csai_" + saison)
            if saison not in liste_saison:
                liste_saison.append(saison)
                var.nb_saison += 1

        mode_de_culture = tab_mode_de_culture_sources[compteur_ligne]
        if mode_de_culture is not None:
            itemset.append("Cmod_" + mode_de_culture)
            if mode_de_culture not in liste_mode_de_culture:
                liste_mode_de_culture.append(mode_de_culture)
                var.nb_mode_de_culture += 1

        systeme_agricole = tab_systeme_agricole_sources[compteur_ligne]
        if systeme_agricole is not None:
            itemset.append("Csys_" + systeme_agricole)
            if systeme_agricole not in liste_systeme_agricole:
                liste_systeme_agricole.append(systeme_agricole)
                var.nb_systeme_agricole += 1

        liste_itemsets.append(itemset)
        compteur_ligne += 1
    return liste_itemsets


def creer_items_couleur(couleur, semaine):
    """
    Cette fonction permet de créer un item s'il y a une couleur en fonction de la semaine.

    Args:
        couleur (str): La couleur de l'item
        semaine (str): La semaine de l'item

    Returns:
        list: Le tableau contenant les items correspondants
    """
    retour = []
    if couleur == s:
        retour = ["s"]
    elif couleur == p:
        retour = ["p"]
    elif couleur == c:
        retour = ["c"]
    elif couleur == sp:
        retour = ["s", "p"]
    elif couleur == sc:
        retour = ["s", "c"]
    elif couleur == pc:
        retour = ["p", "c"]
    elif couleur == spc:
        retour = ["s", "p", "c"]

    for i in range(len(retour)):
        retour[i] = retour[i] + semaine
    return retour


def creer_set_num_lignes_culture_actuelle():
    """
    Cette fonction crée un tableau qui contient tous les numéros de lignes de la culture actuelle.

    Returns:
        list: Le tableau contenant les numéros de lignes de la culture actuelle
    """
    set_retour = set()
    for num_ligne in range(var.ligne_debut_culture_actuelle, var.ligne_fin_culture_actuelle + 1):
        set_retour.add(num_ligne)
    return set_retour
