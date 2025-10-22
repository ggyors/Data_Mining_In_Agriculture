# Librairies
import openpyxl # Pour écrire dans les fichiers excel
import os # Pour le chemin d'accès
from openpyxl.styles import Border, Side, borders # Pour écrire dans les fichiers excel
from sklearn.decomposition import PCA # Pour effectuer une acp
from sklearn.preprocessing import StandardScaler # Pour normaliser les données
from openpyxl.utils import get_column_letter # Pour obtenir la lettre d'une colonne


# Initialisation des couleurs :
vide_ecriture = 'FFFFFFFF'
vide_lecture= '00000000'
spc = 'FF000000'
sp = 'FF9BC77E'
sc = 'FF9B88AA'
s = 'FFC5E0B4'
s2 = 'FFC5E0B3' # Certaines cellules ont cette couleur
s3 = 'FFC5E0B3' # D'autres ont celle-là
pc = 'FF706F73'
p = 'FF70AD47'
c = 'FF7030A0'
dico_code_couleur_vers_couleur = {"s" : s, "p" : p, "c" : c, "sp" : sp, "sc" : sc, "pc" : pc, "spc" : spc}
dico_couleur_vers_code_couleur = {s : "s", s2: "s", s3 : "s", p : "p", c : "c", sp : "sp", sc : "sc", pc : "pc", spc : "spc"}

# Les mots à ne pas prendre en compte lorsque l'on cherche les sources et itinéraires techniques des motifs :
mots_pas_interessant = ["/", " ", "", "du", "des", "de", "le", "la", "les", "ou", "grand"]
dict_changement_mots = {"d'hiver" : "hiver", "d'été" : "été", "d'automne" : "automne", "pc" : "plein champ", "(hors" : "hors",
                        "midi)" : "midi"}

valeurs_possibles_tri_sources = ["distance", "numero"]
valeurs_possibles_tri_motifs = ["distance", "support"]


# Initialisation d'une bordure :
bordure = Border(
    left=Side(border_style=borders.BORDER_THIN, color='00000000'),
    right=Side(border_style=borders.BORDER_THIN, color='00000000'),
    top=Side(border_style=borders.BORDER_THIN, color='00000000'),
    bottom=Side(border_style=borders.BORDER_THIN, color='00000000')
    )

# Initialisation bordure en gras :
bordure_gras = Border(
    left=Side(border_style=borders.BORDER_DOUBLE, color='00000000'),
    right=Side(border_style=borders.BORDER_DOUBLE, color='00000000'),
    top=Side(border_style=borders.BORDER_DOUBLE, color='00000000'),
    bottom=Side(border_style=borders.BORDER_DOUBLE, color='00000000')
    )

# Initialisation d'un alignement :
alignement_centre = openpyxl.styles.Alignment(horizontal='center', vertical='center')
alignement_droite = openpyxl.styles.Alignment(horizontal='right', vertical='center')

scal = StandardScaler()  # Pour normaliser les données
acp = PCA(n_components=2) # Pour effectuer une acp

limite_nombre_de_lignes_in = 1000   # Nombre de lignes maximal dans le fichier d'entrée
limite_nombre_de_lignes_out = 1000  # Nombre de lignes maximal dans le fichier de sortie

# Numéros de colonne de début pour les itinéraires dans excel_in
num_colonne_debut_itineraires_in = 9
colonne_debut_itineraires_in = get_column_letter(num_colonne_debut_itineraires_in)

# Les numéros des colonnes pour les différentes caractéristiques dans excel_in
num_colonne_source_in = 3
colonne_source_in = get_column_letter(num_colonne_source_in)
num_colonne_itineraire_technique_in = 4
colonne_itineraire_technique_in = get_column_letter(num_colonne_itineraire_technique_in)
num_colonne_mode_de_culture_in = 5
colonne_mode_de_culture_in = get_column_letter(num_colonne_mode_de_culture_in)
num_colonne_region_in = 6
colonne_region_in = get_column_letter(num_colonne_region_in)
num_colonne_saison_in = 7
colonne_saison_in = get_column_letter(num_colonne_saison_in)
num_colonne_systeme_agricole_in = 8
colonne_systeme_agricole_in = get_column_letter(num_colonne_systeme_agricole_in)


# Numéros de colonne de début pour les itinéraires dans excel_out
num_colonne_debut_itineraires_out = 5
colonne_debut_itineraires_out = get_column_letter(num_colonne_debut_itineraires_out)

# Les numéros des colonnes pour les différentes caractéristiques dans excel_out
# Caractéristiques des items
num_colonne_mode_de_culture_out = num_colonne_debut_itineraires_out + 52
colonne_mode_de_culture_out = get_column_letter(num_colonne_mode_de_culture_out)
num_colonne_region_out = num_colonne_mode_de_culture_out + 1
colonne_region_out = get_column_letter(num_colonne_region_out)
num_colonne_saison_out = num_colonne_region_out + 1
colonne_saison_out = get_column_letter(num_colonne_saison_out)
num_colonne_systeme_agricole_out = num_colonne_saison_out + 1
colonne_systeme_agricole_out = get_column_letter(num_colonne_systeme_agricole_out)

# Caractéristiques des lignes correspondant aux items
num_colonne_mode_de_culture_out_bilan = num_colonne_mode_de_culture_out + 5
colonne_mode_de_culture_out_bilan = get_column_letter(num_colonne_mode_de_culture_out_bilan)
num_colonne_region_out_bilan = num_colonne_mode_de_culture_out_bilan + 1
colonne_region_out_bilan = get_column_letter(num_colonne_region_out_bilan)
num_colonne_saison_out_bilan = num_colonne_region_out_bilan + 1
colonne_saison_out_bilan = get_column_letter(num_colonne_saison_out_bilan)
num_colonne_systeme_agricole_out_bilan = num_colonne_saison_out_bilan + 1
colonne_systeme_agricole_out_bilan = get_column_letter(num_colonne_systeme_agricole_out_bilan)

largeur_colonnes_bilan = 45 # Largeur des colonnes du bilan

# Légende
num_colonne_debut_legende = num_colonne_debut_itineraires_out + 58
colonne_debut_legende = get_column_letter(num_colonne_debut_legende)
num_colonne_fin_legende = num_colonne_debut_legende + 1
colonne_fin_legende = get_column_letter(num_colonne_debut_legende + 1)

# Chemin d'accès
chemin_acces = os.getcwd()[:-3] # Chemin d'accès au dossier du programme (-3 pour enlever le dossier "src")
chemin_excel_csv = chemin_acces + "\\autres_fichiers\\excel_csv.xlsx"