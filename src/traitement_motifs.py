# Librairies
from math import dist # Distance euclidienne
import numpy as np # Librairie pour les tableaux
from kneed import KneeLocator # Librairie pour trouver le coude (utile pour le nombre de clusters)
from matplotlib import pyplot as plt # Librairie pour les graphiques
from sklearn.cluster import KMeans # Librairie pour le clustering
from skmine.itemsets import LCM # Librairie pour la recherche de motifs fréquents clos
# Fichiers locaux
import src.structures as struct
from src.affichage import * # Fonctions d'affichage
from src.affichage_motifs import afficher_resultat_motifs
from src.outils import transformer_en_motif_unitaire, dict_to_tab
from src.structures import creer_liste_itemsets # Fonction pour créer la liste des itemsets
from src.constantes import scal, acp, num_colonne_debut_itineraires_out # Constantes


def traiter_motifs(ligne_actuelle, nom_culture):
    """
    Cette fonction cherche les items-sets fréquents associés à une culture et les affiche dans un fichier excel.

    Args:
        ligne_actuelle (int): La première ligne à laquelle on désire écrire les résultats
        nom_culture (str): Le nom de la culture actuelle

    Returns:
        int: Le numéro de la dernière ligne d'écriture
    """
    nb_clusters = var.nb_clusters_motifs # Recopie du nombre de clusters pour pouvoir le changer si besoin

    # Création du tableau d'item-sets
    liste_itemsets = creer_liste_itemsets()  # Liste des item-sets

    # Format de liste_itemsets : [[s23, s24, s25], [c2, c3], [p50]] (exemple)
    # Format d'un item : symbole action + numéro de la semaine

    # Conversion de minsup en int. Si c'est inférieur à 1, c'est alors un pourcentage
    if var.minsup < 1.0:
        actual_minsup = int(var.minsup * (var.ligne_fin_culture_actuelle - var.ligne_debut_culture_actuelle + 1))
        # Il y a une nouvelle variable, car on veut utiliser la variable globale minsup mais pas la modifier
        if actual_minsup == 0:
            actual_minsup = 1
    else:
        actual_minsup = int(var.minsup)

    lcm = LCM(min_supp=actual_minsup)   # Création d'un objet de recherche de motifs fréquents clos
    patterns = lcm.fit_transform(liste_itemsets)      # Résultat de la recherche sous forme d'une DataFrame panda

    # Tri des motifs par supports décroissants si c'est l'option choisie
    if var.tri_motifs == "support":
        patterns = patterns.sort_values(by='support', ascending=False)

    """
        Forme de patterns :
       itemset              support
    0  [c12]                2
    1  [p32, p33, p34]      1
    2  [s4, s5, s6]         1
    """

    couleur = ['b', 'g', 'r', 'c', 'm', 'y', 'k', 'w']  # Couleurs pour les clusters

    # Initialisation du tableau d'itemset de la culture :
    taille = 52 * 4 + var.nb_mode_de_culture + var.nb_systeme_agricole + var.nb_region + var.nb_saison
    tableau_itemset_binaire = np.empty((0, taille), int)

    # Le tableau est composé de cette façon : (0 = non, 1 = oui)
    # De 0 à 52, semer
    # De 53 à 104, planter
    # De 105 à 156, cueillir
    # De 157 à 208, cueillir l'année d'après
    # Mode de culture (1 colonne par mode de culture)
    # Système agricole (1 colonne par système agricole)
    # Région (1 colonne par région)
    # Saison (1 colonne par saison)
    # Chaque tableau dans tableau_itemset_binaire correspond à une source de données (une ligne dans le fichier excel)

    # Remplissage du tableau de données de la culture

    # Boucle sur les lignes du tableau d'itemsets fréquents
    # On ajoute à chaque boucle un tableau représentant la ligne dans le tableau tableau_itemset_binaire
    for i in patterns.index:
        couleur_presente = False # Pour savoir si le motif contient une couleur
        # si ce n'est pas le cas on ne le garde pas.

        tab = taille * [0]  # Tableau de données de la ligne

        # Boucle sur les itemsets de la ligne
        for item_actuel in patterns['itemset'][i]:
            # On sélectionne le premier chiffre de l'item
            # 1 = semer, 2 = planter, 3 = cueillir, 4 = cueillir l'année d'après
            action = item_actuel[0]
            # On vérifie que l'item n'est pas une caractéristique
            if action != "C":
                couleur_presente = True
                # On sélectionne les autres chiffres de l'item (numéro de la semaine)
                semaine = int(item_actuel[1:])
                # On met à 1 la case correspondante
                if action == "s":
                    tab[semaine - 1] = 1
                elif action == "p":
                    tab[semaine + 52 - 1] = 1
                elif action == "c":
                    tab[semaine + 104 - 1] = 1
                elif action == "+":
                    tab[semaine + 156 - 1] = 1
            else:
                code = item_actuel[1:4]
                valeur = item_actuel[5:]
                if code == "mod":
                    tab[52 * 4 + struct.liste_mode_de_culture.index(valeur)] = 1
                elif code == "reg":
                    tab[52 * 4 + var.nb_mode_de_culture + struct.liste_region.index(valeur)] = 1
                elif code == "sai":
                    tab[52 * 4 + var.nb_mode_de_culture + var.nb_region + struct.liste_saison.index(valeur)] = 1
                elif code == "sys":
                    tab[52 * 4 + var.nb_mode_de_culture + var.nb_region + var.nb_saison + struct.liste_systeme_agricole.index(valeur)] = 1
        if couleur_presente:
            tableau_itemset_binaire = np.append(tableau_itemset_binaire, [tab], axis=0) # Ajout du tableau de la ligne dans le tableau tableau_itemset_binaire.
        else:
            patterns.drop(i, axis=0, inplace=True) # On supprime la ligne de patterns qui ne contient pas de couleur

    patterns.reset_index(inplace=True) # On réinitialise les index de patterns

    # S'il n'y a pas assez de lignes pour faire des clusters
    if len(tableau_itemset_binaire) <= 1:
        print("Pas assez de données sur les motifs pour cette culture")

        modifier_cellule(x= ligne_actuelle, y=1, valeur="Pas de cluster trouvé pour les motifs", mettre_en_gras=True)
        return ligne_actuelle  # car on n'a rien à écrire

    # ACP :
    scal.fit_transform(tableau_itemset_binaire)  # Normalisation des données

    data_sortie = acp.fit_transform(tableau_itemset_binaire)  # On transforme les données

    # Calcul du nombre de clusters optimal si besoin :
    if not var.choisir_nb_clusters_motifs:
        print("          Détermination du nombre de clusters optimal pour les motifs...")
        # Détermination de n_cluster par deux méthodes puis comparaison
        # Méthode 1 : méthode du coude
        sse = []
        # sse correspond à la somme des carrés des erreurs := la somme des distances entre les points et leur cluster
        # Plus sse est petit, plus le clustering est bon

        # Si la longueur de data_sortie est inférieure à n_clusters_max
        # On prend la longueur de tableau_itemset_binaire comme nombre de clusters
        n_clusters_max = len(data_sortie)

        for k in range(1, n_clusters_max):
            kmeans = KMeans(n_clusters=k).fit(data_sortie)
            sse.append(kmeans.inertia_)

        if sse:
            n1 = KneeLocator(range(1, n_clusters_max), sse, curve="convex", direction="decreasing").elbow
            # n1 = None si on ne trouve pas de coude
            if n1 is None:
                n1 = 2
        else:
            # Si le tableau sse est vide
            n1 = 2

        # Méthode 2 : méthode de la silhouette
        silhouette = []
        # silhouette correspond à la moyenne des distances entre les points et leur cluster
        # Plus silhouette est grande, plus le clustering est bon

        for k in range(2, n_clusters_max):
            kmeans = KMeans(n_clusters=k).fit(data_sortie)
            silhouette.append(kmeans.inertia_)
        if silhouette:
            n2 = np.where(silhouette == np.amax(silhouette))[0][0] + 2
        else:
            n2 = 1

        # On prend la moyenne des deux méthodes (si impair on prend au-dessus)
        nb_clusters = (n1 + n2) // 2 + (n1 + n2) % 2
        print("          ...OK")

    elif nb_clusters > len(data_sortie):
        nb_clusters = len(data_sortie)

    # Calcul des clusters
    kmeans = KMeans(n_clusters=nb_clusters).fit(data_sortie)

    # Pour récupérer les points du cluster en 208 dimensions (pour motif central)
    liste_clusters = scal.inverse_transform(acp.inverse_transform(kmeans.cluster_centers_))

    # Si on veut récupérer des points uniques on transforme la liste
    if not var.motif_gradient:
        liste_clusters = transformer_en_motif_unitaire(liste_clusters)

        # On affiche les clusters si besoin
    if var.afficher_clusters_motifs:
        # On affiche les points avec une couleur qui dépend du cluster

        for j in patterns.index:
            plt.plot(data_sortie[j][0], data_sortie[j][1], c=couleur[kmeans.labels_[j]], marker='o')
            # Affichage du numéro de la ligne
            plt.text(data_sortie[j][0], data_sortie[j][1], '%s' % (str(j)), size=10, zorder=1,
                     color='k')

        # Affichage des centres des clusters
        for j in range(nb_clusters):
            plt.plot(kmeans.cluster_centers_[j][0], kmeans.cluster_centers_[j][1], couleur[j])

        # Liste des centres des clusters : kmeans.cluster_centers_
        # Liste des appartenances de chaque ligne à un cluster : kmeans.labels_ (commence à 0)
        # Tableau de données après acp : data_sortie

    # Tri des clusters par ordre croissant de nombre de lignes pour savoir dans quel ordre les afficher.
    dict_cluster = {}
    for j in range(nb_clusters):
        dict_cluster[j] = 0
    for j in range(len(kmeans.labels_)):
        dict_cluster[kmeans.labels_[j]] += 1
    # Tri du dict_distance par ordre croissant de nombre de lignes
    dict_cluster = dict(sorted(dict_cluster.items(), key=lambda item: item[1]))

    # Impression des résultats dans excel_out

    ligne_actuelle += 10

    modifier_cellule(x=ligne_actuelle, y=1, valeur="Cluster des motifs :", mettre_en_gras=True)
    var.feuille_out.merge_cells('A' + str(ligne_actuelle) + ':' + get_column_letter(num_colonne_debut_itineraires_out - 1) + str(ligne_actuelle))

    ligne_actuelle += 1

    modifier_cellule(x= ligne_actuelle, y=1, valeur="Nombre de sources", mettre_en_italique=True)
    modifier_cellule(x=ligne_actuelle, y=2, valeur="Liste des sources", mettre_en_italique=True)
    modifier_cellule(x=ligne_actuelle, y=3, valeur="Source (confiance)", mettre_en_italique=True)
    modifier_cellule(x=ligne_actuelle, y=4, valeur="Intitulé de l'itinéraire technique (confiance)", mettre_en_italique=True)

    ligne_actuelle += 1

    afficher_legende_caracteristiques_bilan(ligne_actuelle) # Affichage de la légende des caractéristiques bilan

    # Parcours des clusters
    for cluster_boucle in range(nb_clusters):
        modifier_cellule_pour_csv(x=var.ligne_fichier_csv_actuelle, y=1, valeur=nom_culture) # Enregistrement du nom de la culture

        index_patterns_tries = []  # Liste des index des itemsets dans le tableau patterns (dans l'ordre correspondant au tri)

        # Numéro du bon cluster (dans l'ordre croissant)
        num_cluster = list(dict_cluster)[cluster_boucle]  # Commence à 0.
        nombre_de_lignes_cluster = dict_cluster[num_cluster]

        ligne_actuelle += 1 #Saut de ligne pour espacer les clusters

        afficher_motif_central(ligne_actuelle, num_cluster, liste_clusters, cluster_boucle + 1)

        ligne_actuelle += 2 # Il s'agit de la ligne d'écriture actuelle dans le fichier excel de sortie

        # Affichage des motifs triés par ordre croissant de distance au motif central
        if var.tri_motifs == "distance":
            dict_distance = {} # dict_distance = {(str) numéro de ligne : (int) distance par rapport au centre du cluster}

            # Parcours des lignes
            for j in patterns.index:
                cluster = kmeans.labels_[j]  # Cluster de la ligne j
                if cluster == num_cluster:
                    point_courant = (data_sortie[j][0], data_sortie[j][1])
                    centre = kmeans.cluster_centers_[cluster]
                    dict_distance[str(j)] = dist(point_courant, centre)
            # Tri du dict_distance par ordre croissant de distance
            dict_distance = dict(sorted(dict_distance.items(), key=lambda item: item[1]))

            # On remplit l'index avec le dictionnaire pour le cluster actuel
            dict_to_tab(dict_distance, index_patterns_tries)

        # Affichage des motifs triés par ordre décroissant de nombre d'occurrences (support)
        elif var.tri_motifs == "support":
            # Parcours des motifs
            for j in patterns.index:
                cluster = kmeans.labels_[j]  # Cluster de la ligne j
                if cluster == num_cluster:  # Si le motif appartient au cluster actuel
                    index_patterns_tries.append(j)

        # Affichage des motifs
        ligne_actuelle = afficher_resultat_motifs(ligne_actuelle, index_patterns_tries, patterns, nombre_de_lignes_cluster, cluster_boucle + 1, nom_culture)