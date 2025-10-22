# Fichiers locaux
from src.outils import ajouter_element_dict_compteur, max_dict_compteur_confiance # Fonctions pour les dictionnaires compteur
from src.affichage import * # Fonctions d'affichage
from src.constantes import * # Outils
import src.variables as var # Variables globales
import src.structures as struct # Structures de données


def afficher_resultat_sources(ligne_actuelle, lignes_triees, nombre_de_lignes_cluster, nom_culture):
    """
    Cette fonction affiche le résultat pour les sources dans la feuille de sortie, pour un cluster donné.

    Args:
        ligne_actuelle (int): La ligne où on doit écrire
        lignes_triees (list): Le tableau contenant les numéros des lignes dans le bon ordre
        nombre_de_lignes_cluster (int): Le nombre de lignes dans le cluster
        nom_culture (str): Le nom de la culture

    Returns:
        int: La ligne vide après la dernière ligne du dernier cluster
    """
    ligne_debut_cluster = ligne_actuelle - 2

    # Les dictionnaires pour savoir quelles caractéristiques écrire pour chaque cluster
    dict_mode_de_culture_cluster = {}
    dict_region_cluster = {}
    dict_saison_cluster = {}
    dict_systeme_agricole_cluster = {}

    ligne_debut_cluster_csv = var.ligne_fichier_csv_actuelle # On sauvegarde la ligne de début du cluster pour le csv
    var.ligne_fichier_csv_actuelle += 1 # On saute une ligne dans le fichier csv

    for num_ligne in lignes_triees:
        index_tableaux = num_ligne - var.ligne_debut_culture_actuelle # L'index correspondant dans les tableaux de stockage
        # Écriture du numéro de ligne
        source = struct.tab_source_sources[index_tableaux]
        if source is None:  # Si la source est vide, on n'affiche rien
            source = ""
        intitule_itk = struct.tab_intitule_itk_sources[index_tableaux]
        if intitule_itk is None:  # Si l'intitulé est vide, on n'affiche rien
            intitule_itk = ""

        # Écriture du numéro de ligne et de la source
        modifier_cellule(x=ligne_actuelle, y=1, valeur= "Ligne n° " + str(num_ligne))
        modifier_cellule(x= ligne_actuelle, y=2)
        modifier_cellule(x= ligne_actuelle, y=3, valeur= source)
        modifier_cellule(x= ligne_actuelle, y=4, valeur= intitule_itk)

        # Écriture dans le fichier csv
        modifier_cellule_pour_csv(x=var.ligne_fichier_csv_actuelle, y=1, valeur= nom_culture)
        modifier_cellule_pour_csv(x=var.ligne_fichier_csv_actuelle, y=2, valeur= "Ligne n° " + str(num_ligne))
        modifier_cellule_pour_csv(x=var.ligne_fichier_csv_actuelle, y=5, valeur= source)
        modifier_cellule_pour_csv(x=var.ligne_fichier_csv_actuelle, y=5, valeur= intitule_itk)

        # Ajout des caractéristiques
        mode_de_culture = struct.tab_mode_de_culture_sources[index_tableaux]
        modifier_cellule(x=ligne_actuelle, y=num_colonne_mode_de_culture_out, valeur=mode_de_culture)
        ajouter_element_dict_compteur(dict_mode_de_culture_cluster, mode_de_culture)

        modifier_cellule_pour_csv(x=var.ligne_fichier_csv_actuelle, y=num_colonne_mode_de_culture_out + 1, valeur=mode_de_culture)

        region = struct.tab_region_sources[index_tableaux]
        modifier_cellule(x=ligne_actuelle, y=num_colonne_region_out, valeur=region)
        ajouter_element_dict_compteur(dict_region_cluster, region)

        modifier_cellule_pour_csv(x=var.ligne_fichier_csv_actuelle, y=num_colonne_region_out + 1, valeur=region)

        saison = struct.tab_saison_sources[index_tableaux]
        modifier_cellule(x=ligne_actuelle, y=num_colonne_saison_out, valeur=saison)
        ajouter_element_dict_compteur(dict_saison_cluster, saison)

        modifier_cellule_pour_csv(x=var.ligne_fichier_csv_actuelle, y=num_colonne_saison_out + 1, valeur=saison)

        systeme_agricole = struct.tab_systeme_agricole_sources[index_tableaux]
        modifier_cellule(x=ligne_actuelle, y=num_colonne_systeme_agricole_out, valeur=systeme_agricole)
        ajouter_element_dict_compteur(dict_systeme_agricole_cluster, systeme_agricole)

        modifier_cellule_pour_csv(x=var.ligne_fichier_csv_actuelle, y=num_colonne_systeme_agricole_out + 1, valeur=systeme_agricole)

        compteur_colonne = num_colonne_debut_itineraires_out   # La première colonne où on voit des couleurs dans excel_out
        for couleur in struct.tab_couleurs_itineraires[index_tableaux]:
            if couleur is None: # Ajout de la bordure si c'est vide
                modifier_cellule(x=ligne_actuelle, y=compteur_colonne)
            else:
                modifier_cellule(x=ligne_actuelle, y=compteur_colonne, couleur=couleur)

                # Écriture dans le fichier csv
                modifier_cellule_pour_csv(x=var.ligne_fichier_csv_actuelle, y=compteur_colonne + 1, valeur=dico_couleur_vers_code_couleur[couleur])

            compteur_colonne += 1

            if num_ligne in struct.dict_coordonnees_plus: # Ajout des "+"
                for colonne in struct.dict_coordonnees_plus[num_ligne]:
                    modifier_cellule(x=ligne_actuelle, y=colonne + 1, valeur="+")

                    # Lecture du code couleur dans le fichier "excel_csv"
                    code_couleur = var.feuille_csv.cell(row=var.ligne_fichier_csv_actuelle, column=colonne + 1).value
                    # Écriture dans le fichier csv
                    if code_couleur is None:
                        code_couleur = ""
                    modifier_cellule_pour_csv(x=var.ligne_fichier_csv_actuelle, y=colonne + 2, valeur=code_couleur + "+")

        ligne_actuelle += 1
        var.ligne_fichier_csv_actuelle += 1

    # Affichage des caractéristiques des clusters
    res_mode_de_culture_cluster = max_dict_compteur_confiance(dict_mode_de_culture_cluster)
    afficher_caracteristique(x=ligne_debut_cluster + 1, y=num_colonne_mode_de_culture_out, mettre_en_gras=True,
                             tab_caracteristiques=res_mode_de_culture_cluster[0],
                             numerateur=res_mode_de_culture_cluster[1], denominateur=nombre_de_lignes_cluster,
                             ligne_debut_cluster_csv=ligne_debut_cluster_csv)
    res_region_cluster = max_dict_compteur_confiance(dict_region_cluster)
    afficher_caracteristique(x=ligne_debut_cluster + 1, y=num_colonne_region_out, mettre_en_gras=True,
                             tab_caracteristiques=res_region_cluster[0],
                             numerateur=res_region_cluster[1], denominateur=nombre_de_lignes_cluster,
                             ligne_debut_cluster_csv=ligne_debut_cluster_csv)
    res_saison_cluster = max_dict_compteur_confiance(dict_saison_cluster)
    afficher_caracteristique(x=ligne_debut_cluster + 1, y=num_colonne_saison_out, mettre_en_gras=True,
                             tab_caracteristiques=res_saison_cluster[0],
                             numerateur=res_saison_cluster[1], denominateur=nombre_de_lignes_cluster,
                             ligne_debut_cluster_csv=ligne_debut_cluster_csv)
    res_systeme_agricole_cluster = max_dict_compteur_confiance(dict_systeme_agricole_cluster)
    afficher_caracteristique(x=ligne_debut_cluster + 1, y=num_colonne_systeme_agricole_out, mettre_en_gras=True,
                             tab_caracteristiques=res_systeme_agricole_cluster[0],
                             numerateur=res_systeme_agricole_cluster[1], denominateur=nombre_de_lignes_cluster,
                             ligne_debut_cluster_csv=ligne_debut_cluster_csv)

    return ligne_actuelle
