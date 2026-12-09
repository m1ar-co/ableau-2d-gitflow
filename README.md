\# Tableau 2D - TP Git (GitFlow), variante 10



Programme Python en console qui permet de créer, afficher et analyser un tableau à deux dimensions grâce à un menu interactif.



\## Lancer le programme



Python 3 est nécessaire.



```bash

python classe7.py

```



\## Utilisation



Le menu principal propose :



1\. \*\*Taille du tableau\*\* : choisir le nombre de lignes et de colonnes.

2\. \*\*Création du tableau\*\* : remplir le tableau à la main, ou automatiquement avec des nombres de 0 à 100.

3\. \*\*Affichage du tableau\*\*.

4\. \*\*Exécution des fonctions\*\* : ouvre le menu des traitements.

5\. \*\*Quitter\*\*.



\## Fonctions disponibles



\- \*\*a\*\* : diagonales principale et secondaire

\- \*\*b\*\* : somme des éléments au-dessus de la diagonale principale

\- \*\*c\*\* : minimum des maximums des lignes, avec sa position

\- \*\*d\*\* : remplacer les éléments inférieurs à la somme de la 1re ligne par cette somme

\- \*\*e\*\* : somme des éléments positifs des lignes sans zéro



\## Organisation des branches



\- `main` : version stable

\- `develop` : développement, où sont fusionnées les branches `feature/...`ss

