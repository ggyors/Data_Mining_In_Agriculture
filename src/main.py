# Librairies
import time # Pour chronométrer le programme
from matplotlib import pyplot as plt # Pour afficher les graphiques
# Fichiers locaux
import src.structures as struct # Importation des structures de données
import src.variables as var # Importation des variables
from src.affichage import modifier_cellule # Fonction pour modifier une cellule dans excel_out
from src.divers import verifier_valeurs_parametres, fin, init_excel # Fonctions diverses
from src.outils import trouver_valeurs_distinctes # Fonction outil
from src.structures import creer_tab_caracteristique_systeme_agricole, creer_tab_caracteristique, creer_tab_couleurs_et_plus
# Importation des fonctions de création des structures de données
from src.traitement_sources import traiter_sources  # Importation des fonctions de traitement des sources
from src.traitement_motifs import traiter_motifs # Importation des fonctions de traitement des motifs
from src.constantes import *  # Importation des constantes


def main():
    """
    Fonction principale du programme.
    """

    # Initialisation d'un chronomètre
    start = time.perf_counter()
    print("Début du programme")

    var.chemin_excel_in = chemin_acces + "\\autres_fichiers\\excel_in.xlsx" # Chemin vers le fichier excel d'entrée
    var.chemin_excel_out = chemin_acces + "excel_out.xlsx" # Chemin vers le fichier excel de sortie
    var.num_culture = 0 # Numéro de la première culture à traiter (commence à 0)
    var.nb_culture = 50 # Nombre de cultures à traiter
    var.choisir_nb_clusters_sources = False # True si on veut choisir le nombre de clusters par ligne, False sinon
    var.nb_clusters_sources = 3 # True si on veut choisir le nombre de clusters par ligne, False sinon
    var.choisir_nb_clusters_motifs = False # Nombre de clusters pour les lignes si choisir_nb_cluster_ligne est True
    var.nb_clusters_motifs = 3 # Nombre de clusters pour les motifs si choisir_nb_cluster_motif est True
    var.tri_sources = "numero" # "distance" : tri par distance au centre du cluster, "numero" : tri par numéro de ligne
    var.tri_motifs = "support" # "distance" : tri par distance au centre du cluster, "support" : tri par support décroissant
    var.afficher_clusters_sources = False # True si on veut afficher les clusters des sources, False sinon
    var.afficher_clusters_motifs = False # True si on veut afficher les clusters pour les motifs, False sinon
    var.minsup = 1 # Valeur de minsup pour la recherche d'itemset clos
    var.motif_gradient = False # True si on veut colorer les motifs par gradient, False sinon
    var.clarte_gradient = 0.15 # Valeur de clarté pour le gradient (proche de 0 → clair, proche de 1 → foncé)
    var.affichage_complique = False # True si on veut afficher les sources et intitulés des motifs avec SPMF, False sinon

    # Vérification de la valeur des paramètres
    verifier_valeurs_parametres()


    workbook_in = openpyxl.load_workbook(var.chemin_excel_in)  # Ouverture du fichier excel_in
    var.feuille_in = workbook_in.active  # On récupère la première feuille

    workbook_out = openpyxl.load_workbook(var.chemin_excel_out)  # Ouverture du fichier excel_out
    var.feuille_out = workbook_out.active  # On récupère la première feuille

    workbook_csv = openpyxl.load_workbook(chemin_excel_csv)  # Ouverture du fichier excel_csv
    var.feuille_csv = workbook_csv.active  # On récupère la première feuille

    # On vide la feuille excel_csv
    var.feuille_csv.delete_cols(1, var.feuille_csv.max_column)
    var.feuille_csv.delete_rows(1, var.feuille_csv.max_row)


    # Boucle sur le fichier excel_in
    culture_ok = 0  # Nombre de cultures ajoutées
    compteur_boucle = 0  # Compteur de boucle
    ligne_in = 3  # Numéro de la ligne de lecture actuelle dans excel_in
    # Parcours du fichier excel_in pour traiter chaque culture
    while culture_ok != var.nb_culture:
        # Détermination de la ligne de fin de la culture
        longueur_culture_actuelle = 0  # Longueur de la culture actuelle (nombre de lignes de données)
        fin_culture = False  # Booléen pour savoir si on a atteint la fin de la culture
        while not fin_culture:
            # On utilise la deuxième colonne, où chaque culture est associée à un nombre (commence à 1).
            if var.feuille_in.cell(row=ligne_in + longueur_culture_actuelle + 1, column=2).value is None:
                longueur_culture_actuelle += 1
                if longueur_culture_actuelle > limite_nombre_de_lignes_in:  # Si la longueur dépasse 1000, on considère qu'il n'y a pas d'autre culture
                    print("Il n'y a plus d'autres cultures")
                    print("FIN DU PROGRAMME")
                    fin(workbook_out, workbook_csv, start)
                    exit()
            else:
                fin_culture = True  # Fin de la culture
        longueur_culture_actuelle -= 2  # On enlève 2, car on a deux lignes de trop

        # Si on n'est pas encore à la culture que l'on veut traiter
        if compteur_boucle < var.num_culture:
            compteur_boucle += 1
            ligne_in += longueur_culture_actuelle + 3

        else: # On est à la culture que l'on veut traiter
            # On récupère le nom de la culture
            nom_culture = var.feuille_in.cell(row=ligne_in, column=4).value
            print("*************** TRAITEMENT DE LA CULTURE NUMERO " + str(compteur_boucle + culture_ok) + " : " + nom_culture + " ***************")
            if nom_culture is None:  # Si il n'y a plus de culture
                print("Il n'y a plus de culture dans le fichier excel_in")
            else:  # Sinon on traite la culture
                # On récupère le numéro de la première ligne de la culture
                var.ligne_debut_culture_actuelle = ligne_in + 2  # +2, car il y a une ligne vide puis le corrigé
                var.ligne_fin_culture_actuelle = var.ligne_debut_culture_actuelle + longueur_culture_actuelle - 1

                # -1, car sinon on compte deux fois la première ligne

                num_actuel = var.num_culture + culture_ok  # Numéro de la culture actuelle

                # Si le numéro, a un seul chiffre, on rajoute 0 devant (pour trier les fenêtres)
                if num_actuel < 10:
                    nom_feuille = '0' + str(num_actuel) + ") " + nom_culture
                else:
                    nom_feuille = str(num_actuel) + ") " + nom_culture

                if len(nom_feuille) >= 30:  # Si le nom de la culture est trop long
                    nom_feuille = nom_feuille[:30]  # On le coupe à 31 caractères

                if nom_feuille in workbook_out.sheetnames:  # Si la feuille existe déjà
                    var.feuille_out = workbook_out[nom_feuille]
                    workbook_out.remove(var.feuille_out)  # On la supprime

                # Création de la feuille
                var.feuille_out = workbook_out.create_sheet(nom_feuille)

                init_excel()  # On initialise le fichier excel de sortie

                # Remplissage des tableaux de stockage :
                creer_tab_couleurs_et_plus()
                struct.tab_source_sources = creer_tab_caracteristique(num_colonne_source_in)
                struct.tab_intitule_itk_sources = creer_tab_caracteristique(num_colonne_itineraire_technique_in)
                struct.tab_region_sources = creer_tab_caracteristique(num_colonne_region_in)
                struct.tab_saison_sources = creer_tab_caracteristique(num_colonne_saison_in)
                struct.tab_mode_de_culture_sources = creer_tab_caracteristique(num_colonne_mode_de_culture_in)
                struct.tab_systeme_agricole_sources = creer_tab_caracteristique_systeme_agricole(num_colonne_systeme_agricole_in)

                # On cherche le nombre de caractéristiques différentes pour chaque type
                trouver_valeurs_region = trouver_valeurs_distinctes(struct.tab_region_sources)
                var.nb_region = trouver_valeurs_region[0] # Le nombre de régions différentes
                struct.liste_region = trouver_valeurs_region[1] # Les régions différentes

                trouver_valeurs_saison = trouver_valeurs_distinctes(struct.tab_saison_sources, saison=True)
                var.nb_saison = trouver_valeurs_saison[0] # Le nombre de saisons différentes
                struct.liste_saison = trouver_valeurs_saison[1] # Les saisons différentes

                trouver_valeurs_mode_de_culture = trouver_valeurs_distinctes(struct.tab_mode_de_culture_sources)
                var.nb_mode_de_culture = trouver_valeurs_mode_de_culture[0] # Le nombre de modes de culture différents
                struct.liste_mode_de_culture = trouver_valeurs_mode_de_culture[1] # Les modes de culture différents

                trouver_valeurs_systeme_agricole = trouver_valeurs_distinctes(struct.tab_systeme_agricole_sources)
                var.nb_systeme_agricole = trouver_valeurs_systeme_agricole[0] # Le nombre de systèmes agricoles différents
                struct.liste_systeme_agricole = trouver_valeurs_systeme_agricole[1] # Les systèmes agricoles différents

                longueur_culture_actuelle = len(struct.tab_source_sources)  # On met à jour la longueur de la culture actuelle

                # Clustering sur les lignes de la culture
                if not var.choisir_nb_clusters_sources or var.nb_clusters_sources != 0: # Traitement des sources
                    print("     Traitement des sources...")
                    ligne_out = traiter_sources(nom_culture)
                    print("      ...OK")
                    if var.afficher_clusters_sources:
                        plt.title("Cluster des sources pour la culture " + nom_culture)
                        plt.show()
                else: # Pas de traitement des sources
                    modifier_cellule(x=1, y=1, valeur="Nombre de cluster nul pour les lignes", mettre_en_gras=True)
                    ligne_out = 2

                # Clustering sur les motifs fréquents
                if not var.choisir_nb_clusters_motifs or var.nb_clusters_motifs != 0: # Traitement des motifs
                    print("     Traitement des motifs...")
                    traiter_motifs(ligne_actuelle=ligne_out, nom_culture=nom_culture)
                    print("     ...OK")
                    # Affichage du graphique à la fin pour ne pas bloquer l'exécution du reste du programme (optionnel)
                    if var.afficher_clusters_motifs:
                        plt.title("Cluster des motifs pour la culture " + nom_culture)
                        plt.show()
                else: # Pas de traitement des motifs
                    modifier_cellule(x=ligne_out, y=1, valeur="Nombre de cluster nul pour les motifs", mettre_en_gras=True)

                # On passe à la culture suivante
                ligne_in = var.ligne_fin_culture_actuelle + 2  # On saute deux lignes pour arriver au nom de la culture suivante
                culture_ok += 1  # On augmente de 1 le nombre de cultures ajoutées
                workbook_out.save(var.chemin_excel_out) # Sauvegarde pour pouvoir voir ce qui a été fait si on quitte avant la fin

    fin(workbook_out, workbook_csv, start)

if __name__ == "__main__":
    main()

