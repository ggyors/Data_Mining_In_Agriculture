# Librairies
import time # Mesure du temps d'exécution
import sys # Pour rediriger la sortie standard
import pandas as pd # Pour la conversion en csv
from spmf import Spmf # SPMF
# Fichiers locaux
import src.variables as var # Les variables
from src.affichage import modifier_cellule
from src.constantes import * # Les constantes


def verifier_valeurs_parametres():
    """
    Cette fonction vérifie la valeur des paramètres.
    Si quelque chose ne va pas, un message d'erreur s'affiche et le programme s'arrête.
    """
    if type(var.tri_sources) != str:
        print("Erreur sur la valeur du tri pour les sources (tri_sources)")
        print("La valeur de ce paramètre doit être une chaine de caractère")
        print("Vous avez rentré un objet de type", type(var.tri_sources))
        exit()
    elif var.tri_sources not in valeurs_possibles_tri_sources:
        print("Erreur sur la valeur du tri pour les sources (tri_sources)")
        print("Les valeurs doivent être l'une de ces valeurs :", valeurs_possibles_tri_sources)
        print("Vous avez rentré", var.tri_sources)
        exit()

    if type(var.tri_motifs) != str:
        print("Erreur sur la valeur du tri pour les motifs (tri_motifs)")
        print("La valeur de ce paramètre doit être une chaine de caractère")
        print("Vous avez rentré un objet de type", type(var.tri_motifs))
        exit()
    elif var.tri_motifs not in valeurs_possibles_tri_motifs:
        print("Erreur sur la valeur du tri pour les motifs (tri_motifs)")
        print("Les valeurs doivent être l'une de ces valeurs :", valeurs_possibles_tri_motifs)
        print("Vous avez rentré", var.tri_motifs)
        exit()

    if type(var.nb_culture) != int:
        print("Erreur sur la valeur du nombre de culture (nb_culture)")
        print("La valeur de ce paramètre doit être un entier")
        print("Vous avez rentré un objet de type", type(var.nb_culture))
        exit()
    elif var.nb_culture < 1:
        print("Erreur sur la valeur du nombre de culture (nb_culture)")
        print("La valeur de ce paramètre ne peut pas être inférieure à 1")
        print("La valeur : '", var.nb_culture, "' n'est pas correcte")
        exit()

    if type(var.nb_clusters_motifs) != int:
        print("Erreur sur la valeur du nombre de clusters pour les motifs (nb_clusters_motifs)")
        print("La valeur de ce paramètre doit être un entier")
        print("Vous avez rentré un objet de type", type(var.nb_clusters_motifs))
        exit()
    elif var.nb_clusters_motifs < 0:
        print("Erreur sur la valeur du nombre de clusters pour les motifs (nb_clusters_motifs)")
        print("La valeur de ce paramètre ne peut pas être inférieure à 0")
        print("La valeur : '", var.nb_clusters_motifs, "' n'est pas correcte")
        exit()

    if type(var.nb_clusters_sources) != int:
        print("Erreur sur la valeur du nombre de clusters pour les sources (nb_clusters_sources)")
        print("La valeur de ce paramètre doit être un entier")
        print("Vous avez rentré un objet de type", type(var.nb_clusters_sources))
        exit()
    elif var.nb_clusters_sources < 0:
        print("Erreur sur la valeur du nombre de clusters pour les sources (nb_clusters_sources)")
        print("La valeur de ce paramètre ne peut pas être inférieure à 0")
        print("La valeur : '", var.nb_clusters_sources, "' n'est pas correcte")
        exit()

    if type(var.minsup) != float and type(var.minsup) != int:
        print("Erreur sur la valeur de minsup (minsup)")
        print("La valeur de ce paramètre doit être un entier ou un réel")
        print("Vous avez rentré un objet de type", type(var.minsup))
        exit()
    elif var.minsup < 0:
        print("Erreur sur la valeur de minsup (minsup)")
        print("La valeur de ce paramètre ne peut pas être inférieure à 0")
        print("La valeur : '", var.minsup, "' n'est pas correcte")
        exit()

    if var.clarte_gradient >= 1.0 or var.clarte_gradient <= 0.0:
        print("Erreur sur la valeur de la carté du gradient (clarte_gradient)")
        print("La valeur de ce paramètre doit être comprise entre 0 et 1 (exclu)")
        print("La valeur : '", var.clarte_gradient, "' n'est pas correcte")
        exit()

    elif type(var.choisir_nb_clusters_sources) != bool:
        print("Erreur sur la valeur du choix du nombre de clusters pour les sources (choisir_nb_clusters_sources)")
        print("Les valeurs doivent être des booléens (True ou False)")
        print("Vous avez rentré", var.choisir_nb_clusters_sources)
        exit()

    if type(var.choisir_nb_clusters_motifs) != bool:
        print("Erreur sur la valeur du choix du nombre de clusters pour les motifs (choisir_nb_clusters_motifs)")
        print("La valeur de ce paramètre doit être une chaine de caractère")
        print("Vous avez rentré un objet de type", type(var.choisir_nb_clusters_motifs))
        exit()

    if type(var.afficher_clusters_sources) != bool:
        print("Erreur sur la valeur du choix de l'affichage des clusters pour les sources (afficher_clusters_sources)")
        print("Les valeurs doivent être des booléens (True ou False)")
        print("Vous avez rentré", var.afficher_clusters_sources)
        exit()

    if type(var.afficher_clusters_motifs) != bool:
        print("Erreur sur la valeur du choix de l'affichage des clusters pour les motifs (afficher_clusters_motifs)")
        print("Les valeurs doivent être des booléens (True ou False)")
        print("Vous avez rentré", var.afficher_clusters_motifs)
        exit()

    if type(var.motif_gradient) != bool:
        print("Erreur sur la valeur du choix de l'affichage des motifs centraux avec un gradient (motif_gradient)")
        print("Les valeurs doivent être des booléens (True ou False)")
        print("Vous avez rentré", var.motif_gradient)
        exit()

    # Vérification de la présence des fichiers excel
    if not os.path.exists(var.chemin_excel_in):  # Si le fichier n'existe pas
        print("Le fichier d'entrée", var.chemin_excel_in, "n'existe pas")
        exit()

    if not os.path.exists(var.chemin_excel_out):  # Si le fichier n'existe pas
        print("Le fichier de sortie", var.chemin_excel_out, "n'existe pas")
        exit()


def item_set_mining_sur_mots(mots_input, nombre_lignes):
    """
    Cette fonction permet de déterminer les trois patterns les plus fréquents dans un ensemble de phrases.

    Args:
        mots_input (list): Un tableau de tableaux de mots
        nombre_lignes (int): Le nombre de sources du motif

    Returns:
        list: Un tableau de tableaux de la forme : [chaine de caractère à afficher, confiance]
    """
    # On supprime les sorties de la console
    with open(os.devnull, 'w') as null_file:
        sys.stdout.flush()
        sys.stderr.flush()
        stdout_fd = os.dup(sys.stdout.fileno())
        stderr_fd = os.dup(sys.stderr.fileno())
        os.dup2(null_file.fileno(), sys.stdout.fileno())
        os.dup2(null_file.fileno(), sys.stderr.fileno())

    # On transforme les mots en nombres et on les stocke dans mots_input_transforme
    # On sauvegarde aussi les mots correspondants à chaque numéro dans dict_transforme
    mots_input_transforme = []
    mots_apparus = []
    index_actuel = 0
    dict_transforme = {}

    for index_phrase in range(len(mots_input)):
        phrase_transforme = []
        phrase = mots_input[index_phrase]
        for mot in phrase:
            if mot not in mots_apparus:
                phrase_transforme.append(index_actuel)
                mots_apparus.append(mot)
                dict_transforme[mot] = index_actuel
                index_actuel += 1
            else:
                phrase_transforme.append(dict_transforme[mot])
        mots_input_transforme.append(phrase_transforme)

    # Écriture dans le fichier input.txt
    with open(chemin_acces + "\\autres_fichiers\\input.txt", "w") as f:
        for index_phrase in range(len(mots_input_transforme)):
            f.write(" ".join(str(index) for index in mots_input_transforme[index_phrase]))
            f.write(" -1 -2\n")

    # On règle minsup pour que le support absolu soit 1
    if len(mots_input_transforme) == 1:
        minsup = 1
    else:
        minsup = 1 / (len(mots_input_transforme) - 1)

    # On lance l'algorithme
    spmf = Spmf(algorithm_name="CloSpan", input_filename=chemin_acces + "\\autres_fichiers\\input.txt",
                output_filename=chemin_acces +"\\autres_fichiers\\output.txt", arguments=[str(minsup) + "%"],
                spmf_bin_location_dir=chemin_acces + "\\autres_fichiers")
    spmf.run()
    dataframe = spmf.to_pandas_dataframe(pickle=False).sort_values(by="sup", ascending=False)

    # Récupération des trois patterns les plus fréquents
    tab_retour = []
    if len(dataframe) < 3:
        nb_patterns = len(dataframe)
    else:
        nb_patterns = 3
    for index_phrase in range(nb_patterns):
        string_affichage = ""
        # On récupère l'élément de la ligne i après le tri du dataframe
        tab_actuel = dataframe.iloc[index_phrase]["pattern"][0]
        for index in tab_actuel:
            if index != " ":
                string_affichage += mots_apparus[int(index)] + " "

        confiance = dataframe.iloc[index_phrase]["sup"] / nombre_lignes
        tab_retour.append([string_affichage, round(confiance,2)])

    # On rétablit stdout et stderr
    os.dup2(stdout_fd, sys.stdout.fileno())
    os.dup2(stderr_fd, sys.stderr.fileno())
    os.close(stdout_fd)
    os.close(stderr_fd)

    return tab_retour


def init_excel():
    """
    Cette fonction permet de modifier une feuille Excel de façon à afficher clairement les mois et les semaines.
    La fonction ne sauvegarde pas le fichier excel de sortie.
    """

    # Changement largeur des colonnes
    # Trois premières colonnes :
    var.feuille_out.column_dimensions['A'].width = 20 # Support
    var.feuille_out.column_dimensions['B'].width = 2 # Lignes
    var.feuille_out.column_dimensions['C'].width = 50 # Source
    var.feuille_out.column_dimensions['D'].width = 50 # Intitulé

    for i in range(num_colonne_debut_itineraires_out, num_colonne_debut_itineraires_out + 52):
        var.feuille_out.column_dimensions[get_column_letter(i)].width = 5

    # Écriture des mois
    # Liste des mois
    mois = ['Janvier', 'Février', 'Mars', 'Avril', 'Mai', 'Juin', 'Juillet', 'Août', 'Septembre', 'Octobre', 'Novembre',
            'Décembre']

    diff_colonnes = [0, 5, 9, 13, 17, 22, 26, 31, 35, 39, 44, 48, 52] # Nombre de colonnes entre le mois actuel et janvier

    # Boucle sur les mois
    for i in range(12):
        modifier_cellule(x=1, y=num_colonne_debut_itineraires_out + diff_colonnes[i], valeur=mois[i], couleur='FFD8D8D8', mettre_en_gras=True)
        var.feuille_out.merge_cells(get_column_letter(num_colonne_debut_itineraires_out + diff_colonnes[i]) + '1:' +
                                    get_column_letter(num_colonne_debut_itineraires_out + diff_colonnes[i+1] - 1) + '1')

    # Écriture des numéros des semaines
    for i in range(52):
        modifier_cellule(x=2, y=i + num_colonne_debut_itineraires_out, valeur=i + 1, couleur='FFD8D8D8', mettre_en_gras=True)

    # Ajout de la légende :
    var.feuille_out.column_dimensions[colonne_debut_legende].width = 18
    var.feuille_out.column_dimensions[colonne_fin_legende].width = 25


    modifier_cellule(x=6, y=num_colonne_debut_legende, valeur='Légende :', couleur='FFD8D8D8', mettre_en_gras=True)
    var.feuille_out.merge_cells(colonne_debut_legende + '6:' + colonne_fin_legende + '6')
    modifier_cellule(x=7, y=num_colonne_debut_legende, couleur=p)
    modifier_cellule(x=7, y=num_colonne_debut_legende + 1, valeur="Planter")
    modifier_cellule(x=8, y=num_colonne_debut_legende, couleur=sp)
    modifier_cellule(x=8, y=num_colonne_debut_legende + 1, valeur="Semer + Planter")
    modifier_cellule(x=9, y=num_colonne_debut_legende, couleur=s)
    modifier_cellule(x=9, y=num_colonne_debut_legende + 1, valeur="Semer")
    modifier_cellule(x=10, y=num_colonne_debut_legende, couleur=sc)
    modifier_cellule(x=10, y=num_colonne_debut_legende + 1, valeur="Semer + Cueillir")
    modifier_cellule(x=11, y=num_colonne_debut_legende, couleur=c)
    modifier_cellule(x=11, y=num_colonne_debut_legende + 1, valeur="Cueillir")
    modifier_cellule(x=12, y=num_colonne_debut_legende, couleur=pc)
    modifier_cellule(x=12, y=num_colonne_debut_legende + 1, valeur="Planter + Cueillir")
    modifier_cellule(x=13, y=num_colonne_debut_legende, couleur=spc)
    modifier_cellule(x=13, y=num_colonne_debut_legende + 1, valeur="Semer + Planter + Cueillir")
    modifier_cellule(x=14, y=num_colonne_debut_legende, valeur="+")
    modifier_cellule(14, num_colonne_debut_legende + 1, "Cueillir l'année d'après")

    # Légende pour les caractéristiques des motifs
    modifier_cellule(x=1, y=num_colonne_mode_de_culture_out, valeur="Mode de culture", mettre_en_gras=True)
    var.feuille_out.column_dimensions[colonne_mode_de_culture_out].width = 30
    var.feuille_out.merge_cells(colonne_mode_de_culture_out + '1:' + colonne_mode_de_culture_out + '2')
    modifier_cellule(x=1, y=num_colonne_region_out, valeur="Région", mettre_en_gras=True)
    var.feuille_out.column_dimensions[colonne_region_out].width = 30
    var.feuille_out.merge_cells(colonne_region_out + '1:' + colonne_region_out + '2')
    modifier_cellule(x=1, y=num_colonne_saison_out, valeur="Saison", mettre_en_gras=True)
    var.feuille_out.column_dimensions[colonne_saison_out].width = 50
    var.feuille_out.merge_cells(colonne_saison_out + '1:' + colonne_saison_out + '2')
    modifier_cellule(x=1, y=num_colonne_systeme_agricole_out, valeur="Système agricole", mettre_en_gras=True)
    var.feuille_out.column_dimensions[colonne_systeme_agricole_out].width = 30
    var.feuille_out.merge_cells(colonne_systeme_agricole_out + '1:' + colonne_systeme_agricole_out + '2')


def fin(workbook_out, workbook_cluster, start):
    """
    Cette fonction permet d'enregistrer le fichier de sortie et d'imprimer le temps d'exécution.

    Args:
        workbook_out (openpyxl.workbook): Le fichier excel de sortie
        workbook_cluster (openpyxl.workbook): Le fichier excel des clusters
        start (float): Le temps de début d'exécution
    """
    # Sauvegarde du fichier excel_out
    workbook_out._sheets.sort(key=lambda ws: ws.title)
    workbook_out.save(var.chemin_excel_out)

    # Enregistrement du fichier excel pour l'application de recherche
    workbook_cluster.save(chemin_excel_csv)
    # Conversion du fichier excel en csv
    pd.read_excel(chemin_excel_csv).to_csv(chemin_acces + "\\autres_fichiers\\cluster.csv", index=False, header=False, sep=";")

    # Affichage temps d'exécution
    end = time.perf_counter()   # Fin du chronomètre
    print("Temps d'exécution : " + str(end - start) + " secondes")
