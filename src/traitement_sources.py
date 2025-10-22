# Librairies
import numpy as np # Pour utiliser des tableaux
from openpyxl.styles import PatternFill # Pour utiliser les couleurs
from sklearn.exceptions import ConvergenceWarning # Pour ignorer les lignes doubles
from sklearn.utils._testing import ignore_warnings # Pour ignorer les coudes non trouvés
from sklearn.cluster import KMeans # Pour le clustering
from kneed import KneeLocator # Pour trouver le coude
import matplotlib.pyplot as plt # Pour afficher les clusters

# Fichiers locaux
from src.structures import creer_dict_distances, creer_tab_binaire_itineraire # Pour créer les tableaux de données
from src.affichage_sources import * # Pour utiliser la fonction d'affichage des sources
from src.outils import transformer_en_motif_unitaire, dict_to_tab  # Fonctions outils


@ignore_warnings(category=UserWarning) # Ignorer les coudes non trouvés
@ignore_warnings(category=ConvergenceWarning)  # Ignorer les lignes doubles
def traiter_sources(nom_culture):
    """
    Cette fonction affiche les lignes correspondant à une culture donnée dans un fichier excel.
    Ces lignes sont regroupées par cluster, dans l'ordre du document.
    Attention, la fonction ne sauvegarde pas le fichier excel de sortie.

    Args:
        nom_culture (str): Le nom de la culture à traiter

    Returns:
        int: Le numéro de la ligne courante
    """
    tab_binaire_itineraire = creer_tab_binaire_itineraire()
    # Tableau utilisé pour retenir les caractéristiques des motifs fréquents :

    nb_clusters = var.nb_clusters_sources  # Récupération du nombre de clusters pour pouvoir le modifier si besoin

    couleur = ['b', 'g', 'r', 'c', 'm', 'y', 'k', 'w']  # Couleurs pour les clusters

    # S'il n'y a pas assez de lignes pour faire des clusters
    if len(tab_binaire_itineraire) <= 1:
        print("Pas assez de données sur les sources pour cette culture")
        modifier_cellule(x=3, y=1, valeur="Pas assez de données sur les sources pour cette culture", mettre_en_gras=True)
        var.feuille_out.merge_cells('A3:C3')
        for ligne in range(var.ligne_debut_culture_actuelle, var.ligne_fin_culture_actuelle + 1):  # Parcours des lignes de la culture
            for colonne in range(num_colonne_debut_itineraires_in, num_colonne_debut_itineraires_in + 52):  # Parcours des colonnes
                cell_in = var.feuille_in.cell(ligne, colonne)
                cell_out = var.feuille_out.cell(ligne - var.ligne_debut_culture_actuelle + 3, colonne - 7)
                cell_out.border = bordure
                if cell_in.fill.start_color.index != vide_lecture:
                    cell_out.fill = PatternFill(start_color=cell_in.fill.start_color.index, fill_type='solid')
        return 5  # 5, car on laisse de la place pour écrire "Pas de cluster pour les lignes"

    # ACP :
    scal.fit_transform(tab_binaire_itineraire)  # Normalisation des données
    data_sortie_acp = acp.fit_transform(tab_binaire_itineraire)  # On transforme les données

    # Calcul du nombre de clusters optimal si besoin :
    if not var.choisir_nb_clusters_sources:
        # Détermination de n_cluster par deux méthodes puis comparaison
        # Méthode 1 : méthode du coude
        sse = []
        # sse correspond à la somme des carrés des erreurs := la somme des distances entre les points et leur cluster
        # Plus sse est petit, plus le clustering est bon

        # Si la longueur de data_sortie_acp est inférieure à n_clusters_max
        # On prend la longueur de donnees_culture_binaire comme nombre de clusters
        n_clusters_max = len(data_sortie_acp)

        for k in range(1, n_clusters_max):
            kmeans = KMeans(n_clusters=k).fit(data_sortie_acp)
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
        # Plus la valeur de silhouette est grande, plus le clustering est bon

        for k in range(2, n_clusters_max):
            kmeans = KMeans(n_clusters=k).fit(data_sortie_acp)
            silhouette.append(kmeans.inertia_)
        if silhouette:
            n2 = np.where(silhouette == np.amax(silhouette))[0][0] + 2
        else:
            n2 = 1

        # On prend la moyenne des deux méthodes (si impair on prend au-dessus)
        nb_clusters = (n1 + n2) // 2 + (n1 + n2) % 2

    elif nb_clusters > len(data_sortie_acp):
        nb_clusters = len(data_sortie_acp)

    # Calcul des clusters
    kmeans = KMeans(n_clusters=nb_clusters).fit(data_sortie_acp)

    # Pour récupérer les points du cluster en 208 dimensions (pour motif central)
    liste_clusters = scal.inverse_transform(acp.inverse_transform(kmeans.cluster_centers_))

    # Si on veut récupérer des points uniques on transforme la liste
    if not var.motif_gradient:
        liste_clusters = transformer_en_motif_unitaire(liste_clusters)

    # On affiche les clusters si besoin
    if var.afficher_clusters_sources:
        # On affiche les points avec une couleur qui dépend du cluster
        for j in range(var.ligne_fin_culture_actuelle - var.ligne_debut_culture_actuelle + 1):
            plt.plot(data_sortie_acp[j][0], data_sortie_acp[j][1], c=couleur[kmeans.labels_[j]], marker='o')
            # Affichage du numéro de la ligne
            plt.text(data_sortie_acp[j][0], data_sortie_acp[j][1], '%s' % (str(j + var.ligne_debut_culture_actuelle)), size=10, zorder=1, color='k')

        # Affichage des centres des clusters
        for j in range(nb_clusters):
            plt.plot(kmeans.cluster_centers_[j][0], kmeans.cluster_centers_[j][1], couleur[j])

    # Liste des centres des clusters : kmeans.cluster_centers_
    # Liste des appartenances de chaque ligne à un cluster : kmeans.labels_ (commence à 0)
    # Tableau de données après acp : data_sortie_acp

    # Tri des clusters par ordre croissant de nombre de lignes
    dict_cluster = {}
    for j in range(nb_clusters):
        dict_cluster[j] = 0
    for j in range(len(kmeans.labels_)):
        dict_cluster[kmeans.labels_[j]] += 1
    # Tri du dictionnaire par ordre croissant de nombre de lignes
    dict_cluster = dict(sorted(dict_cluster.items(), key=lambda item: item[1]))

    # Écriture des clusters dans excel_out
    ligne_actuelle = 3  # Ligne d'écriture dans excel_out

    modifier_cellule(x=1, y=1, valeur="Cluster des sources :", mettre_en_gras=True)
    var.feuille_out.merge_cells('A1:' + get_column_letter(num_colonne_debut_itineraires_out - 1) + '1')
    # Écriture légende pour les sources
    modifier_cellule(x=2, y=1, valeur="Numéro de la ligne", mettre_en_italique=True)
    modifier_cellule(x=2, y=2)
    modifier_cellule(x=2, y=3, valeur="Nom de la source", mettre_en_italique=True)
    modifier_cellule(x=2, y=4, valeur="Intitulé de l'itinéraire technique", mettre_en_italique=True)

    # Parcours des clusters pour remplir numero_lignes_triees dans le bon ordre selon le tri sélectionné.
    for cluster_boucle in range(nb_clusters):
        modifier_cellule_pour_csv(x=var.ligne_fichier_csv_actuelle, y=1, valeur=nom_culture) # Enregistrement du nom de la culture

        numero_lignes_triees = [] # Liste des numéros de lignes par cluster (dans l'ordre correspondant au tri)

        # Numéro du bon cluster (dans l'ordre croissant)
        num_cluster = list(dict_cluster)[cluster_boucle]  # Commence à 0.
        nombre_de_lignes_cluster = dict_cluster[num_cluster]

        ligne_actuelle += 1

        afficher_motif_central(ligne_actuelle, num_cluster, liste_clusters, cluster_boucle + 1)

        ligne_actuelle += 2

        if var.tri_sources == "distance":
            # Le dictionnaire est trié par odre croissant de distance au centre du cluster
            dict_distance = creer_dict_distances(num_cluster, data_sortie_acp, kmeans)
            # Clé = numéro de ligne, valeur = distance par rapport au centre du cluster

            # On remplit l'index avec le dictionnaire pour le cluster actuel
            dict_to_tab(dict_distance, numero_lignes_triees)

        elif var.tri_sources == "numero":
            # On remplit un tableau temporaire avec les numéros de ligne
            for j in range(var.ligne_debut_culture_actuelle, var.ligne_fin_culture_actuelle + 1):
                cluster = kmeans.labels_[j - var.ligne_debut_culture_actuelle]  # Cluster de la ligne j
                if cluster == num_cluster:
                    numero_lignes_triees.append(j)
        # Affichage des lignes en utilisant numero_lignes_triees
        ligne_actuelle = afficher_resultat_sources(ligne_actuelle, numero_lignes_triees, nombre_de_lignes_cluster, nom_culture)
    ligne_actuelle += 1
    return ligne_actuelle