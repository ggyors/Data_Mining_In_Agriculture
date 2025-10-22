# Librairies
from openpyxl.styles import Border  # Bordures et couleurs
# Fichiers locaux
import src.variables as var # Variables globales
from src.outils import color_to_hexa, combine_hex_values # Fonctions pour les couleurs
from src.constantes import * # Constantes


def modifier_cellule(x, y, valeur=None, couleur=None, aligner_au_centre=True, mettre_en_gras=False,
                     mettre_en_italique=False, aligner_a_droite=False, grosse_bordure=False):
    """
    Cette fonction permet de modifier une cellule dans le fichier excel de sortie

    Args:
        x (int): La ligne où on veut écrire
        y (int): La colonne où on désire écrire
        valeur (str): La valeur à écrire
        couleur (str): La couleur de la cellule
        aligner_au_centre (bool): Un booléen qui indique si on désire appliquer l'alignement
        mettre_en_gras (bool): Un booléen qui indique si on désire mettre en gras
        mettre_en_italique (bool): Un booléen qui indique si on désire mettre en italique
        aligner_a_droite (bool): Un booléen qui indique si on désire aligner à droite
        grosse_bordure (bool): Un booléen qui indique si on désire une grosse bordure
    """
    cell = var.feuille_out.cell(row=x, column=y)

    if couleur is not None:
        cell.fill = openpyxl.styles.PatternFill(start_color=couleur, fill_type='solid')
    if grosse_bordure:
        cell.border = bordure_gras
    else:
        cell.border = bordure
    if aligner_au_centre:
        cell.alignment = alignement_centre
    if aligner_a_droite:
        cell.alignment = alignement_droite
    cell.value = valeur
    cell.font = openpyxl.styles.Font(bold=mettre_en_gras, italic=mettre_en_italique)


def modifier_cellule_pour_csv(x, y, valeur=None):
    """
    Cette fonction permet de modifier une cellule dans le fichier csv de sortie

    Args:
        x (int): La ligne où on veut écrire
        y (int): La colonne où on désire écrire
        valeur (str): La valeur à écrire
    """
    cell = var.feuille_csv.cell(row=x, column=y)
    cell.value = valeur


def afficher_legende_caracteristiques_bilan(ligne):
    """
    Cette fonction permet d'afficher la légende pour les caractéristiques bilan des clusters juste au-dessus des clusters.

    Args:
        ligne (int): La ligne d'écriture (2 lignes au-dessus de la première ligne du cluster)
    """

    ligne_plus_un = str(ligne + 1) # Conversion en str pour pouvoir concaténer
    ligne_str = str(ligne) # Conversion en str pour pouvoir concaténer

    modifier_cellule(x=ligne, y=num_colonne_mode_de_culture_out_bilan, valeur="Mode de culture (Bilan)", mettre_en_gras=True)
    var.feuille_out.column_dimensions[colonne_mode_de_culture_out_bilan].width = largeur_colonnes_bilan
    var.feuille_out.merge_cells(colonne_mode_de_culture_out_bilan + ligne_str + ':' + colonne_mode_de_culture_out_bilan + ligne_plus_un)

    modifier_cellule(x=ligne, y=num_colonne_region_out_bilan, valeur="Région (Bilan)", mettre_en_gras=True)
    var.feuille_out.column_dimensions[colonne_region_out_bilan].width = largeur_colonnes_bilan
    var.feuille_out.merge_cells(colonne_region_out_bilan + ligne_str + ':' + colonne_region_out_bilan + ligne_plus_un)

    modifier_cellule(x=ligne, y=num_colonne_saison_out_bilan, valeur="Saison (Bilan)", mettre_en_gras=True)
    var.feuille_out.column_dimensions[colonne_saison_out_bilan].width = largeur_colonnes_bilan
    var.feuille_out.merge_cells(colonne_saison_out_bilan + ligne_str + ':' + colonne_saison_out_bilan + ligne_plus_un)

    modifier_cellule(x=ligne, y=num_colonne_systeme_agricole_out_bilan, valeur="Système agricole (Bilan)", mettre_en_gras=True)
    var.feuille_out.column_dimensions[colonne_systeme_agricole_out_bilan].width = largeur_colonnes_bilan
    var.feuille_out.merge_cells(colonne_systeme_agricole_out_bilan + ligne_str + ':' + colonne_systeme_agricole_out_bilan + ligne_plus_un)


def afficher_caracteristique(x, y, tab_caracteristiques, numerateur, denominateur, ligne_debut_cluster_csv=0, mettre_en_gras=False):
    """
    Cette fonction permet d'afficher la ou les caractéristiques présentes dans tab_caractéristiques dans la feuille de sortie.

    Args:
        tab_caracteristiques (list): Un tableau de caractéristiques
        x (int): La ligne d'écriture
        y (int): La colonne d'écriture
        numerateur (int): Le numérateur de la confiance
        denominateur (int): Le dénominateur de la confiance
        ligne_debut_cluster_csv (int): Si ligne_debut_cluster_csv est différent de 0, alors cela signifie qu'on est dans
        le cas où on veut écrire le motif bilan à cette ligne. Sinon, on écrit à la ligne actuelle du fichier csv
        mettre_en_gras (bool): Un booléen qui indique si on désire mettre en gras

    """
    string_affichage = ""
    if len(tab_caracteristiques) == 1:
        string_affichage = tab_caracteristiques[0]
    elif len(tab_caracteristiques) > 1:
        string_affichage = " / ".join(tab_caracteristiques)
    if string_affichage != "":
        confiance = round(numerateur /denominateur,2)
        valeur_affichage = string_affichage + " (" + str(confiance) + " = " + str(numerateur) + "/" + str(denominateur) + ")"
        modifier_cellule(x=x, y=y, valeur=valeur_affichage, mettre_en_gras=mettre_en_gras)
        if ligne_debut_cluster_csv ==0:
            # Enregistrement dans le fichier csv des caractéristiques
            modifier_cellule_pour_csv(x=var.ligne_fichier_csv_actuelle, y=y+1, valeur=valeur_affichage)
        else:
            # Enregistrement dans le fichier csv des caractéristiques des motifs centraux
            modifier_cellule_pour_csv(x=ligne_debut_cluster_csv, y=y+1, valeur=valeur_affichage)
            # Quand on est ici on écrit forcément les caractéristiques des centres de cluster donc on rajoute un attribut spécial
            modifier_cellule_pour_csv(x=ligne_debut_cluster_csv, y=2, valeur="centre_cluster")

    else: # S'il n'y a pas de caractéristique, on écrit pour mettre une bordure
        modifier_cellule(x=x, y=y)


def afficher_motif_central(ligne_actuelle, num_cluster, coordonnees_des_centres, cluster_boucle):
    """
    Cette fonction permet d'afficher Le deux premières lignes de chaque cluster. (Cluster x et motif central).

    Args:
        ligne_actuelle (int): La ligne actuelle du fichier excel de sortie, c'est la ligne avec écrit "Cluster x"
        num_cluster (int): Le numéro du cluster actuel
        coordonnees_des_centres (list): La liste des coordonnées des centres des clusters
        cluster_boucle (int): Le numéro du cluster en cours de traitement
    """
    # Écriture du numéro du cluster
    modifier_cellule(x=ligne_actuelle, y=1, valeur="Cluster " + str(cluster_boucle), mettre_en_gras=True)
    var.feuille_out.merge_cells('A' + str(ligne_actuelle) + ':' + get_column_letter(num_colonne_debut_itineraires_out - 1)  + str(ligne_actuelle))
    ligne_actuelle += 1

    # Écriture du motif central
    modifier_cellule(x=ligne_actuelle, y=1, valeur="Motif central :  ", mettre_en_gras=True, mettre_en_italique=True,
                     aligner_a_droite=True)
    var.feuille_out.merge_cells('A' + str(ligne_actuelle) + ':' + get_column_letter(num_colonne_debut_itineraires_out - 1) + str(ligne_actuelle))


    tab_couleurs_cluster = 52 * [""] # Tableau qui contient des codes indiquant la couleur du motif central pour chaque semaine
    for colonne in range(num_colonne_debut_itineraires_out, num_colonne_debut_itineraires_out + 52):
        tab_actions = coordonnees_des_centres[num_cluster]

        if tab_actions[colonne - num_colonne_debut_itineraires_out] == 1:  # Semer
            if tab_actions[colonne + 52 - num_colonne_debut_itineraires_out] == 1:  # Planter
                if tab_actions[colonne + 52 * 2 - num_colonne_debut_itineraires_out] == 1:  # Cueillir
                    tab_couleurs_cluster[colonne - num_colonne_debut_itineraires_out] = "spc"
                else:
                    tab_couleurs_cluster[colonne - num_colonne_debut_itineraires_out] = "sp"
            else:
                if tab_actions[colonne + 52 * 2 - num_colonne_debut_itineraires_out] == 1:
                    tab_couleurs_cluster[colonne - num_colonne_debut_itineraires_out] = "sc"
                else:
                    tab_couleurs_cluster[colonne - num_colonne_debut_itineraires_out] = "s"
        else:
            if tab_actions[colonne + 52 - num_colonne_debut_itineraires_out] == 1:
                if tab_actions[colonne + 52 * 2 - num_colonne_debut_itineraires_out] == 1:
                    tab_couleurs_cluster[colonne - num_colonne_debut_itineraires_out] = "pc"
                else:
                    tab_couleurs_cluster[colonne - num_colonne_debut_itineraires_out] = "p"
            else:
                if tab_actions[colonne + 52 * 2 - num_colonne_debut_itineraires_out] == 1:
                    tab_couleurs_cluster[colonne - num_colonne_debut_itineraires_out] = "c"

        # S'il y a l'action cueillir l'année d'après
        if tab_actions[colonne + 52 * 3 - num_colonne_debut_itineraires_out] == 1:
            tab_couleurs_cluster[colonne - num_colonne_debut_itineraires_out] += "+"

    if var.motif_gradient: # Si l'affichage se fait en gradient
        s_hexa = color_to_hexa(s)
        p_hexa = color_to_hexa(p)
        c_hexa = color_to_hexa(c)
        blanc_hexa = color_to_hexa(vide_ecriture)

        for colonne in range(num_colonne_debut_itineraires_out, num_colonne_debut_itineraires_out + 52):
            tab_actions = coordonnees_des_centres[num_cluster]

            couleur = combine_hex_values({s_hexa: tab_actions[colonne - 2], c_hexa: tab_actions[colonne + 52 * 2 - 2],
                                          p_hexa: tab_actions[colonne + 52 - 2], blanc_hexa: var.clarte_gradient})
            if tab_couleurs_cluster[-1] == "+":
                modifier_cellule(x=ligne_actuelle, y=colonne, couleur=couleur, valeur="+", aligner_au_centre=True, grosse_bordure=True)
            else:
                modifier_cellule(x=ligne_actuelle, y=colonne, couleur=couleur, grosse_bordure=True)
    else: # Si l'affichage se fait par couleurs pleines
        colonne = num_colonne_debut_itineraires_out
        for code_couleur in tab_couleurs_cluster:
            if code_couleur != "":
                if code_couleur not in dico_code_couleur_vers_couleur: # S'il y a un + alors on cherche le vrai code couleur
                    modifier_cellule(x=ligne_actuelle, y=colonne, valeur="+", couleur=dico_code_couleur_vers_couleur[code_couleur[:-1]], aligner_au_centre=True, grosse_bordure=True)
                else:
                    modifier_cellule(x=ligne_actuelle, y=colonne, couleur=dico_code_couleur_vers_couleur[code_couleur], grosse_bordure=True)
            else:
                modifier_cellule(x=ligne_actuelle, y=colonne, grosse_bordure=True) # Affichage de la bordure
            colonne += 1

    # Écriture des couleurs dans le fichier csv
    colonne = num_colonne_debut_itineraires_out
    for code_couleur in tab_couleurs_cluster:
        modifier_cellule_pour_csv(x=var.ligne_fichier_csv_actuelle, y=colonne + 1, valeur=code_couleur)
        colonne += 1

    ligne_actuelle += 1