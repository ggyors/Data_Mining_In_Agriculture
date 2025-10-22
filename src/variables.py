# Librairies
from openpyxl.workbook import Workbook

chemin_excel_in = 0 # Chemin vers le fichier excel d'entrée
chemin_excel_out = 0 # Chemin vers le fichier excel de sortie
nb_culture = 0 # Nombre de cultures
num_culture = 0 # Numéro de la culture de début
motif_gradient = 0 # Booléen pour savoir si on veut un motif gradient ou non
clarte_gradient = 0 # Clarté du gradient
nb_clusters_sources = 0 # Nombre de clusters pour les sources
choisir_nb_clusters_sources = 0 # Booléen pour choisir le nombre de clusters pour les sources
afficher_clusters_sources = 0 # Booléen pour afficher les clusters pour les sources
tri_sources = "" # String pour choisir le tri des sources
nb_clusters_motifs = 0 # Nombre de clusters pour les sources
choisir_nb_clusters_motifs = 0 # Booléen pour choisir le nombre de clusters pour les sources
afficher_clusters_motifs = 0 # Booléen pour afficher les clusters pour les sources
tri_motifs = 0 # String pour choisir le tri des sources
minsup = 0 # Support minimal
affichage_complique = 0 # Booléen pour afficher les sources et intitulés des motifs avec SPMF

ligne_debut_culture_actuelle = 0 # Ligne de début de la culture actuelle
ligne_fin_culture_actuelle = 0 # Ligne de fin de la culture actuelle
feuille_in = Workbook().active # Feuille excel d'entrée
feuille_out = Workbook().active # Feuille excel de sortie

ligne_fichier_csv_actuelle = 2 # Ligne actuelle du fichier cluster, commence en haut
feuille_csv = Workbook().active # Feuille excel du fichier cluster contenant les lignes des clusters

# Nombre de caractéristiques différentes pour la culture actuelle (déterminés dans structures.creer_liste_itemsets)
nb_mode_de_culture = 0
nb_systeme_agricole = 0
nb_region = 0
nb_saison = 0