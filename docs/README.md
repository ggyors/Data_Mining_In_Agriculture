# Fouille de données pour l’agriculture

Ce projet a pour but de déterminer les meilleurs intervalles pour planter, cueillir et semer différentes cultures, à
partir des données présentes dans un fichier Excel. Ces données sont issues de l’entreprise *Elzeard*. 
On utilise des méthodes de fouilles de données (item-set mining, clustering, etc.) pour trouver des motifs dans les données
et les rassembler en groupes (clusters) afin de déterminer les meilleurs intervalles pour planter, cueillir et semer en fonction
des différents paramètres.

## Explication du fonctionnement
Le programme prend en entrée un fichier Excel contenant les données de l’entreprise et renvoie un autre fichier Excel.
Ce fichier Excel contient les résultats de l’analyse des données. Une fenêtre graphique peut aussi s’afficher.

Le résultat se sépare en deux parties: les sources et les motifs.

1) Les sources : Ce sont les données brutes du fichier Excel d’entrée.
Elles sont regroupées en clusters. Chaque cluster contient des sources qui ont des valeurs similaires pour les différents
paramètres (période de plantation, récolte, etc.). Un ligne representative du centre du cluster est affichée en haut du cluster.

2) Les motifs : Ce sont des motifs fréquents qui ont été trouvés dans les données. On retrouve la même représentation en
clusters que pour les sources. On retrouve en plus de cela

Pour tous ces clusters, on peut aussi choisir d’afficher un graphique qui représente les différents clusters dans un espace
en 2 dimensions.

De manière plus technique, voilà comment le programme fonctionne globalement :
0 : Détermination des motifs fréquents clos à l’aide de l’algorithme FP-Close de skmine.
1 : Création de vecteurs d’environ 200 dimensions à partir des données.
2 : Réalisation d’une ACP pour projeter les vecteurs dans un espace en 2 dimensions.
3 : Utilisation d’une technique de clustering de type kmeans provenant de sklearn pour regrouper les vecteurs en clusters.


## Auteurs
- Valentin CHEREL
- Nolhan DUMOULIN
- Minh VU
- Gabriel GYORS

# Guide d’utilisation

## Prérequis
- Python 3.10 + (https://www.python.org/downloads/)

Plusieurs librairies sont nécessaires pour faire fonctionner le programme.
On peut utiliser pip pour les installer (https://pip.pypa.io/en/stable/installing/).
Après avoir installé pip, il faut exécuter les commandes suivantes dans un terminal :
- pip install numpy
- pip install matplotlib
- pip install openpyxl
- pip install -U scikit-learn
- pip install scikit-mine
- pip install spmf
- pip install kneed

## Utilisation
- Dans le programme principal, il faut modifier les constantes pour les adapter aux besoins puis exécuter le programme.
Ces constantes se trouvent de la ligne 21 à la ligne 36.
- L’avancement du programme est affiché dans la console et le résultat est enregistré dans le fichier Excel sélectionné.
Pour voir les résultats, il faut fermer le fichier Excel puis le rouvrir.

## Explication des paramètres
- *excel_in* : Le chemin vers le fichier Excel d’entrée.
- *excel_out* : Le chemin vers le fichier Excel de sortie. 
Ces deux paramètres n’ont pas besoin d’être modifié si l’organisation des fichiers n’est pas modifiée.

- *num_culture* : Le numéro de la première culture à traiter. Attention, le numéro de la première culture est 0.
- *nb_culture* : Le nombre de cultures à traiter en partant de la culture numéro num_culture.
On peut mettre nb_culture plus grand que le nombre de cultures restantes pour traiter toutes les cultures restantes.

- *choisir_nb_clusters_sources* : Si True, on choisit le nombre de clusters pour les sources, sinon, un nombre "optimal" est choisi.
- *nb_clusters_sources* : Le nombre de clusters pour les sources si choisir_nb_clusters_sources est à True.
- *choisir_nb_clusters_motifs* : Si True, on choisit le nombre de clusters pour les motifs, sinon, un nombre "optimal" est choisi.
Attention, cela peut être assez long.
- *nb_clusters_motifs* : Le nombre de clusters pour les motifs si choisir_nb_clusters_motifs est à True.

- *tri_sources* : Si ce paramètre vaut "distance", on trie les sources par distance au centre du cluster, si le paramètre
vaut "numero", on trie par numéro de ligne.
- *tri_motifs* : Si ce paramètre vaut "distance", on trie les motifs par distance au centre du cluster, si le paramètre
vaut "support", on trie par support décroissant. (le support est le nombre d’occurence du motif dans les données)

- *afficher_clusters_sources* : Si True, on affiche les clusters des sources dans une fenêtre graphique, sinon, on ne les affiche pas.
- *afficher_clusters_motifs* : Si True, on affiche les clusters des motifs dans une fenêtre graphique, sinon, on ne les affiche pas.

- *minsup* : La valeur de minsup pour la recherche d’itemset clos. Cela correspond au support minimal. Plus la valeur est 
grande, plus le nombre de motifs obtenu sera petit.

- *motif_gradient* : Si True, on colorie le motif du centre du cluster avec un gradient de couleur, sinon, la couleur est fixe.
- *clarte_gradient* : La clarté de ce gradient. Plus la valeur est proche de 0, plus la couleur est claire, plus la valeur
est proche de 1, plus la couleur est foncée.

- *affichage_complique* : Si True, on affiche les sources et intitulés des motifs en utilisant de l’itemset mining avec SPMF,
sinon, une methode plus simple est utilisée. Cela permet de rendre l’exécution plus rapide mais les résultats sont moins
précis.

## Organisation des fichiers
- main.py : Le programme principal
- constantes.py : Les constantes
- variables.py : Les variables globales
- structures.py : Les structures de données et les fonctions associées à leur initialisation
- outils.py : Les petites fonctions utiles
- traitement_sources.py : Les fonctions de traitement pour les sources
- traitement_motifs.py : Les fonctions de traitement pour les motifs
- affichage_sources.py : Les fonctions liées à l’affichage des sources
- affichage_motifs.py : Les fonctions liées à l’affichage des motifs
- divers.py : Le reste des fonctions


### Modifications apportées au fichier excel d’entrée fourni par l’entreprise
- Aux lignes 347, 375 et 399, les cases contenant N+1 ont été remplacées par plusieurs cases contenant ’+’.
- À la culture 1005, les cases vides ont été remplacés par na.