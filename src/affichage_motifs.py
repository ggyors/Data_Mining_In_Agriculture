# Fichiers locaux
from src.outils import * # Fonctions outils
from src.structures import creer_set_num_lignes_culture_actuelle, creer_dict_motif # Fonctions de création de structures de données
from src.affichage import * # Fonctions d'affichage
from src.divers import * # Fonctions diverses (SPMF)
import src.structures as struct # Pour accéder aux structures de données


def afficher_resultat_motifs(ligne_actuelle, index_tries, patterns, nombre_de_lignes_cluster, num_cluster, nom_culture):
    """
    Cette fonction affiche le résultat pour un cluster dans la partie sur les motifs dans la feuille de sortie.

    Args:
        ligne_actuelle (int): La ligne où on doit écrire
        index_tries (list): Le tableau contenant les index de patterns dans le bon ordre
        patterns (DataFrame): Le tableau contenant les itemsets
        nombre_de_lignes_cluster (int): Le nombre de lignes du cluster actuel
        num_cluster (int): Le numéro du cluster actuel
        nom_culture (str): Le nom de la culture actuelle

    Returns:
        int: La ligne vide après la dernière ligne du dernier cluster
    """
    if var.affichage_complique:
        print("          Utilisation de SPMF sur sources et intitulés du cluster " + str(num_cluster) + " ...")

    ligne_debut_cluster = ligne_actuelle - 2
    set_lignes_des_sources_communes = creer_set_num_lignes_culture_actuelle() # Les numéros des lignes où on trouve un itinéraire qui contient tous les itemsets du cluster
    set_lignes_des_sources = set()

    # Dictionnaires pour savoir quelles caractéristiques écrire pour les clusters bilan
    dict_mode_de_culture_cluster_bilan = {}
    dict_region_cluster_bilan = {}
    dict_saison_cluster_bilan = {}
    dict_systeme_agricole_cluster_bilan = {}

    # Dictionnaires pour savoir quelles caractéristiques écrire pour les clusters des motifs
    dict_mode_de_culture_cluster = {}
    dict_region_cluster = {}
    dict_saison_cluster = {}
    dict_systeme_agricole_cluster = {}

    ligne_debut_cluster_csv = var.ligne_fichier_csv_actuelle # On sauvegarde la ligne de début du cluster pour le csv
    var.ligne_fichier_csv_actuelle += 1 # On saute une ligne dans le fichier csv

    # Boucle sur les motifs
    for index in index_tries:
        tab_items = patterns.loc[index]['itemset'] # Tableau contenant l'itemset à afficher sur la ligne actuelle (exemple : ['s23', 'c23', 'c37', '37', 'c38', '+11', '+12'])
        dict_motif = creer_dict_motif(tab_items)   # { '+' : [10, 11], 23 : 'sc', 37 : 'c', 38 : 'c'}

        # Pour l'affichage des caractéristiques des sources du motif
        dict_mode_de_culture_motifs = {}  # {caractéristique : nombre d'occurrences}
        dict_region_motifs = {}
        dict_saison_motifs = {}
        dict_systeme_agricole_motifs = {}

        # Affichage des couleurs des motifs
        for semaine in range(1, 53):    # On parcourt les semaines pour afficher chaque case de la ligne
            # plus_est_present indique si dict_motif contient des + ou non.
            if "+" in dict_motif:
                plus_est_present = True
                semaines_avec_plus = dict_motif["+"]
            else:
                plus_est_present = False
                semaines_avec_plus = []

            if semaine in dict_motif:
                couleur = dico_code_couleur_vers_couleur[dict_motif[semaine]]
                if plus_est_present and semaine in semaines_avec_plus:
                    modifier_cellule(x=ligne_actuelle, y=semaine + num_colonne_debut_itineraires_out - 1, valeur="+", couleur=couleur)
                    modifier_cellule_pour_csv(x=var.ligne_fichier_csv_actuelle, y=semaine + num_colonne_debut_itineraires_out, valeur=dico_couleur_vers_code_couleur[couleur]+ "")
                else:
                    modifier_cellule(x=ligne_actuelle, y=semaine + num_colonne_debut_itineraires_out - 1, couleur=couleur)
                    modifier_cellule_pour_csv(x=var.ligne_fichier_csv_actuelle, y=semaine + num_colonne_debut_itineraires_out, valeur=dico_couleur_vers_code_couleur[couleur])
            else:
                modifier_cellule(x=ligne_actuelle, y=semaine + num_colonne_debut_itineraires_out - 1)

        # Affichage des caractéristiques des motifs et enregistrement dans dict_mode_de_culture_cluster, dict_region_cluster, dict_saison_cluster, dict_systeme_agricole_cluster
        # Ajout des cases vierges au cas où il n'y a pas de caractéristiques (pour avoir de jolies bordures)
        modifier_cellule(x=ligne_actuelle, y=num_colonne_mode_de_culture_out)
        modifier_cellule(x=ligne_actuelle, y=num_colonne_region_out)
        modifier_cellule(x=ligne_actuelle, y=num_colonne_saison_out)
        modifier_cellule(x=ligne_actuelle, y=num_colonne_systeme_agricole_out)

        if "C" in dict_motif:
            for caracteristique in dict_motif["C"]:
                code = caracteristique[:3]
                valeur = caracteristique[4:]
                if code == "mod":
                    modifier_cellule(x=ligne_actuelle, y=num_colonne_mode_de_culture_out, valeur=valeur)
                    modifier_cellule_pour_csv(x=var.ligne_fichier_csv_actuelle, y=num_colonne_mode_de_culture_out + 1, valeur=valeur)
                    if valeur in dict_mode_de_culture_cluster:
                        dict_mode_de_culture_cluster[valeur] += 1
                    else:
                        dict_mode_de_culture_cluster[valeur] = 1
                elif code == "reg":
                    modifier_cellule(x=ligne_actuelle, y=num_colonne_region_out, valeur=valeur)
                    modifier_cellule_pour_csv(x=var.ligne_fichier_csv_actuelle, y=num_colonne_region_out + 1, valeur=valeur)
                    if valeur in dict_region_cluster:
                        dict_region_cluster[valeur] += 1
                    else:
                        dict_region_cluster[valeur] = 1
                elif code == "sai":
                    modifier_cellule(x=ligne_actuelle, y=num_colonne_saison_out, valeur=valeur)
                    modifier_cellule_pour_csv(x=var.ligne_fichier_csv_actuelle, y=num_colonne_saison_out + 1, valeur=valeur)
                    if valeur in dict_saison_cluster:
                        dict_saison_cluster[valeur] += 1
                    else:
                        dict_saison_cluster[valeur] = 1
                elif code == "sys":
                    modifier_cellule(x=ligne_actuelle, y=num_colonne_systeme_agricole_out, valeur=valeur)
                    modifier_cellule_pour_csv(x=var.ligne_fichier_csv_actuelle, y=num_colonne_systeme_agricole_out + 1, valeur=valeur)
                    if valeur in dict_systeme_agricole_cluster:
                        dict_systeme_agricole_cluster[valeur] += 1
                    else:
                        dict_systeme_agricole_cluster[valeur] = 1

        # Recherche des sources correspondant aux motifs
        num_lignes_sources_du_motif = []
        for index_tableaux_sources in range(len(struct.tab_couleurs_itineraires)):
            motif_present = True
            for semaine in dict_motif:
                if semaine == "+":
                    for semaine_avec_plus in dict_motif[semaine]:
                        if struct.tab_couleurs_itineraires[index_tableaux_sources][semaine_avec_plus - 1] is None:
                            motif_present = False
                            break
                elif semaine == "C":
                    for caracteristique in dict_motif[semaine]:
                        code = caracteristique[:3]
                        valeur = caracteristique[4:]
                        if code == "sys":
                            if struct.tab_systeme_agricole_sources[index_tableaux_sources] != valeur:
                                motif_present = False
                                break
                        elif code == "reg":
                            if struct.tab_region_sources[index_tableaux_sources] != valeur:
                                motif_present = False
                                break
                        elif code == "sai":
                            if struct.tab_saison_sources[index_tableaux_sources] != valeur:
                                motif_present = False
                                break
                        elif code == "mod":
                            if struct.tab_mode_de_culture_sources[index_tableaux_sources] != valeur:
                                motif_present = False
                                break
                        else:
                            print("code inconnu : ", code)
                else:
                    if dico_code_couleur_vers_couleur[dict_motif[semaine]] !=\
                            struct.tab_couleurs_itineraires[index_tableaux_sources][semaine - 1]:
                        motif_present = False
                        break
            if motif_present:
                num_lignes_sources_du_motif.append(index_tableaux_sources + var.ligne_debut_culture_actuelle)

        # Pour chaque ligne, on garde seulement les lignes en commun
        set_lignes_des_sources_communes = set_lignes_des_sources_communes.intersection(num_lignes_sources_du_motif)
        set_lignes_des_sources = set_lignes_des_sources.union(num_lignes_sources_du_motif)

        nombre_de_sources_motif_actuel = len(num_lignes_sources_du_motif)

        # Si on utilise SPMF pour trouver les sources et intitulés des ITK
        if var.affichage_complique:
            # Affichage des sources et des intitulés des ITK
            mots_sources_motif = [] # Tableau de tableaux de mots contenant les sources du motif
            mots_intitule_itk_motif = [] # Tableau de tableaux de mots contenant les intitulés des ITK du motif

            # Recherche des mots à afficher pour le nom de la source et l'intitulé de l'ITK
            for num_ligne in num_lignes_sources_du_motif:
                index_tableau = num_ligne - var.ligne_debut_culture_actuelle
                source = struct.tab_source_sources[index_tableau]
                if source is not None:
                    mots_source = struct.tab_source_sources[index_tableau].split(" ")
                    tab_mots = []
                    for mot in mots_source:
                        tab_mots = ajouter_mot_tab(tab_mots, mot)
                    mots_sources_motif.append(tab_mots)
                intitule_itk = struct.tab_intitule_itk_sources[index_tableau]
                if intitule_itk is not None:
                    mots_intitule_itk = struct.tab_intitule_itk_sources[index_tableau].split(" ")
                    tab_mots = []
                    for mot in mots_intitule_itk:
                        tab_mots = ajouter_mot_tab(tab_mots, mot)
                    mots_intitule_itk_motif.append(tab_mots)

            nombre_de_sources_motif_actuel = len(num_lignes_sources_du_motif)

            # Recherche de ce qu'il faut afficher pour la source :
            if mots_sources_motif:
                string_affichage_source = ""
                res_mots_source = item_set_mining_sur_mots(mots_sources_motif, nombre_de_sources_motif_actuel)
                for tab in res_mots_source:
                    string_affichage_source += tab[0] + "(" + str(tab[1]) + ") ; "
                string_affichage_source = string_affichage_source[:-2]
            else:
                string_affichage_source = "." # Affichage d'un point pour cacher le tableau de lignes de la colonne précédente

            # Recherche de ce qu'il faut afficher pour l'intitulé itk :
            string_affichage_intitule_itk = ""
            if mots_intitule_itk_motif:
                res_mots_intitule_itk = item_set_mining_sur_mots(mots_intitule_itk_motif, nombre_de_sources_motif_actuel)
                for tab in res_mots_intitule_itk:
                    string_affichage_intitule_itk += tab[0] + "(" + str(tab[1]) + ") ; "
                string_affichage_intitule_itk = string_affichage_intitule_itk[:-2]

        else:   # Affichage de base
            dict_mots_sources_du_motif = {}
            dict_mots_intitules_itk_du_motif = {}

            # Recherche des mots à afficher pour le nom de la source et l'intitulé de l'ITK
            for num_ligne in num_lignes_sources_du_motif:
                index_tableau = num_ligne - var.ligne_debut_culture_actuelle
                source = struct.tab_source_sources[index_tableau]
                if source is not None:
                    mots_source = struct.tab_source_sources[index_tableau].split(" ")
                    for mot in mots_source:
                        dict_mots_sources_du_motif = ajouter_mot_dict_compteur(dict_mots_sources_du_motif, mot)
                intitule_itk = struct.tab_intitule_itk_sources[index_tableau]
                if intitule_itk is not None:
                    mots_intitule_itk = struct.tab_intitule_itk_sources[index_tableau].split(" ")
                    for mot in mots_intitule_itk:
                        dict_mots_intitules_itk_du_motif = ajouter_mot_dict_compteur(dict_mots_intitules_itk_du_motif, mot)

            # Recherche de ce qu'il faut afficher pour la source :
            string_affichage_source = ""
            res_mots_source = top_3_dict_compteur(dict_mots_sources_du_motif, nombre_de_sources_motif_actuel)
            for res in res_mots_source:
                tab_mots_source = res[0]
                confiance_source = res[1]
                if len(tab_mots_source) == 1:
                    string_affichage_source += tab_mots_source[0] + " (" + str(confiance_source) + ") ; "
                elif len(tab_mots_source) > 1:
                    string_affichage_source += " ".join(tab_mots_source) + " (" + str(confiance_source) + ") ; "
            string_affichage_source = string_affichage_source[:-2]
            if string_affichage_source == "":
                string_affichage_source = "." # Affichage d'un point pour cacher le tableau de lignes de la colonne précédente

            # Recherche de ce qu'il faut afficher pour l'intitulé itk :
            string_affichage_intitule_itk = ""
            res_mots_intitule_itk = top_3_dict_compteur(dict_mots_intitules_itk_du_motif, nombre_de_sources_motif_actuel)
            for res in res_mots_intitule_itk:
                tab_mots_intitule_itk = res[0]
                confiance_intitule_itk = res[1]
                if len(tab_mots_intitule_itk) == 1:
                    string_affichage_intitule_itk += tab_mots_intitule_itk[0] + " (" + str(confiance_intitule_itk) + ") ; "
                elif len(tab_mots_intitule_itk) > 1:
                    string_affichage_intitule_itk += " ".join(tab_mots_intitule_itk) + " (" + str(confiance_intitule_itk) + ") ; "
            string_affichage_intitule_itk = string_affichage_intitule_itk[:-2]

        # Affichage des sources et intitule itk du motif
        modifier_cellule(x=ligne_actuelle, y=1, valeur= str(nombre_de_sources_motif_actuel))
        modifier_cellule(x=ligne_actuelle, y=2, valeur=str(num_lignes_sources_du_motif))
        modifier_cellule(x=ligne_actuelle, y=3, valeur= string_affichage_source, aligner_au_centre=False)
        modifier_cellule(x=ligne_actuelle, y=4, valeur=string_affichage_intitule_itk, aligner_au_centre=False)

        # Affichage dans le fichier csv
        modifier_cellule_pour_csv(x=var.ligne_fichier_csv_actuelle, y=1, valeur= nom_culture)
        modifier_cellule_pour_csv(x=var.ligne_fichier_csv_actuelle, y=2, valeur= str(nombre_de_sources_motif_actuel))
        modifier_cellule_pour_csv(x=var.ligne_fichier_csv_actuelle, y=3, valeur=str(num_lignes_sources_du_motif))
        modifier_cellule_pour_csv(x=var.ligne_fichier_csv_actuelle, y=4, valeur= string_affichage_source)
        modifier_cellule_pour_csv(x=var.ligne_fichier_csv_actuelle, y=5, valeur=string_affichage_intitule_itk)

        # On parcourt les lignes en remplissant les dictionnaires
        for ligne in num_lignes_sources_du_motif:
            # On récupère les caractéristiques de la ligne
            mode_de_culture = struct.tab_mode_de_culture_sources[ligne - var.ligne_debut_culture_actuelle]
            ajouter_element_dict_compteur(dict_mode_de_culture_motifs, mode_de_culture)
            region = struct.tab_region_sources[ligne - var.ligne_debut_culture_actuelle]
            ajouter_element_dict_compteur(dict_region_motifs, region)
            saison = struct.tab_saison_sources[ligne - var.ligne_debut_culture_actuelle]
            ajouter_element_dict_compteur(dict_saison_motifs, saison)
            systeme_agricole = struct.tab_systeme_agricole_sources[ligne - var.ligne_debut_culture_actuelle]
            ajouter_element_dict_compteur(dict_systeme_agricole_motifs, systeme_agricole)

        # Affichage caractéristique motif bilan
        res_mode_de_culture = max_dict_compteur_confiance(dict_mode_de_culture_motifs)
        afficher_caracteristique(x=ligne_actuelle, y=num_colonne_mode_de_culture_out_bilan,
                                 tab_caracteristiques=res_mode_de_culture[0],
                                 numerateur=res_mode_de_culture[1], denominateur=nombre_de_sources_motif_actuel)
        ajouter_element_dict_compteur(dict_mode_de_culture_cluster_bilan, res_mode_de_culture[0])

        res_region = max_dict_compteur_confiance(dict_region_motifs)
        afficher_caracteristique(x=ligne_actuelle, y=num_colonne_region_out_bilan,
                                 tab_caracteristiques=res_region[0],
                                 numerateur=res_region[1], denominateur=nombre_de_sources_motif_actuel)
        ajouter_element_dict_compteur(dict_region_cluster_bilan, res_region[0])

        res_saison = max_dict_compteur_confiance(dict_saison_motifs)
        afficher_caracteristique(x=ligne_actuelle, y=num_colonne_saison_out_bilan,
                                 tab_caracteristiques=res_saison[0],
                                 numerateur=res_saison[1], denominateur=nombre_de_sources_motif_actuel)
        ajouter_element_dict_compteur(dict_saison_cluster_bilan, res_saison[0])

        res_systeme_agricole = max_dict_compteur_confiance(dict_systeme_agricole_motifs)
        afficher_caracteristique(x=ligne_actuelle, y=num_colonne_systeme_agricole_out_bilan,
                                 tab_caracteristiques=res_systeme_agricole[0],
                                 numerateur=res_systeme_agricole[1], denominateur=nombre_de_sources_motif_actuel)
        ajouter_element_dict_compteur(dict_systeme_agricole_cluster_bilan, res_systeme_agricole[0])

        ligne_actuelle += 1
        var.ligne_fichier_csv_actuelle += 1

    if var.affichage_complique:
        print("          ...OK") # Fin de la partie avec SPMF qui ralentit

    # Affichage des caractéristiques des clusters motifs (pas bilan)
    res_mode_de_culture = max_dict_compteur_confiance(dict_mode_de_culture_cluster)
    afficher_caracteristique(x=ligne_debut_cluster + 1, y=num_colonne_mode_de_culture_out,
                             tab_caracteristiques=res_mode_de_culture[0],
                             numerateur=res_mode_de_culture[1], denominateur=nombre_de_lignes_cluster, mettre_en_gras=True,
                             ligne_debut_cluster_csv=ligne_debut_cluster_csv)

    res_region = max_dict_compteur_confiance(dict_region_cluster)
    afficher_caracteristique(x=ligne_debut_cluster + 1, y=num_colonne_region_out,
                            tab_caracteristiques=res_region[0],
                            numerateur=res_region[1], denominateur=nombre_de_lignes_cluster, mettre_en_gras=True,
                            ligne_debut_cluster_csv=ligne_debut_cluster_csv)

    res_saison = max_dict_compteur_confiance(dict_saison_cluster)
    afficher_caracteristique(x=ligne_debut_cluster + 1, y=num_colonne_saison_out,
                            tab_caracteristiques=res_saison[0],
                            numerateur=res_saison[1], denominateur=nombre_de_lignes_cluster, mettre_en_gras=True,
                            ligne_debut_cluster_csv=ligne_debut_cluster_csv)

    res_systeme_agricole = max_dict_compteur_confiance(dict_systeme_agricole_cluster)
    afficher_caracteristique(x=ligne_debut_cluster + 1, y=num_colonne_systeme_agricole_out,
                            tab_caracteristiques=res_systeme_agricole[0],
                            numerateur=res_systeme_agricole[1], denominateur=nombre_de_lignes_cluster, mettre_en_gras=True,
                            ligne_debut_cluster_csv=ligne_debut_cluster_csv)

    # Affichage des lignes communes
    if len(set_lignes_des_sources_communes) == 0:
        string_a_afficher = "Aucune ligne commune"
    elif len(set_lignes_des_sources_communes) == 1:
        string_a_afficher = "Ligne commune : " + str(set_lignes_des_sources_communes.pop())
    else:
        string_a_afficher = "Lignes communes : "
        for ligne in set_lignes_des_sources_communes:
            string_a_afficher += str(ligne) + ", "
        string_a_afficher = string_a_afficher[:-2]

    modifier_cellule(x=ligne_debut_cluster, y=num_colonne_debut_itineraires_out, valeur=string_a_afficher)
    var.feuille_out.merge_cells('E' + str(ligne_debut_cluster) + ':K' + str(ligne_debut_cluster))

    # Réinitialisation des dictionnaires des caractéristiques des motifs
    dict_mode_de_culture_motifs = {}  # {caractéristique : nombre d'occurrences}
    dict_region_motifs = {}
    dict_saison_motifs = {}
    dict_systeme_agricole_motifs = {}

    # On parcourt les lignes en remplissant les dictionnaires
    for ligne in set_lignes_des_sources:
        # On récupère les caractéristiques de la ligne
        mode_de_culture = struct.tab_mode_de_culture_sources[ligne - var.ligne_debut_culture_actuelle]
        ajouter_element_dict_compteur(dict_mode_de_culture_motifs, mode_de_culture)
        region = struct.tab_region_sources[ligne - var.ligne_debut_culture_actuelle]
        ajouter_element_dict_compteur(dict_region_motifs, region)
        saison = struct.tab_saison_sources[ligne - var.ligne_debut_culture_actuelle]
        ajouter_element_dict_compteur(dict_saison_motifs, saison)
        systeme_agricole = struct.tab_systeme_agricole_sources[ligne - var.ligne_debut_culture_actuelle]
        ajouter_element_dict_compteur(dict_systeme_agricole_motifs, systeme_agricole)

    nombre_de_sources_cluster = len(set_lignes_des_sources)

    # Affichage des caractéristiques bilan des clusters à partir des sources correspondant aux motifs
    res_mode_de_culture = max_dict_compteur_confiance(dict_mode_de_culture_motifs)
    afficher_caracteristique(x=ligne_debut_cluster + 1, y=num_colonne_mode_de_culture_out_bilan, mettre_en_gras=True,
                            tab_caracteristiques=res_mode_de_culture[0],
                            numerateur=res_mode_de_culture[1], denominateur=nombre_de_sources_cluster,
                            ligne_debut_cluster_csv=ligne_debut_cluster_csv)

    res_region = max_dict_compteur_confiance(dict_region_motifs)
    afficher_caracteristique(x=ligne_debut_cluster + 1, y=num_colonne_region_out_bilan, mettre_en_gras=True,
                            tab_caracteristiques=res_region[0],
                            numerateur=res_region[1], denominateur=nombre_de_sources_cluster,
                            ligne_debut_cluster_csv=ligne_debut_cluster_csv)

    res_saison = max_dict_compteur_confiance(dict_saison_motifs)
    afficher_caracteristique(x=ligne_debut_cluster + 1, y=num_colonne_saison_out_bilan, mettre_en_gras=True,
                            tab_caracteristiques=res_saison[0],
                            numerateur=res_saison[1], denominateur=nombre_de_sources_cluster,
                            ligne_debut_cluster_csv=ligne_debut_cluster_csv)

    res_systeme_agricole = max_dict_compteur_confiance(dict_systeme_agricole_motifs)
    afficher_caracteristique(x=ligne_debut_cluster + 1, y=num_colonne_systeme_agricole_out_bilan, mettre_en_gras=True,
                            tab_caracteristiques=res_systeme_agricole[0],
                            numerateur=res_systeme_agricole[1], denominateur=nombre_de_sources_cluster,
                            ligne_debut_cluster_csv=ligne_debut_cluster_csv)

    return ligne_actuelle