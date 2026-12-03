# Comparaison

## Comparer les répertoires

*Panneau > Comparer les répertoires* compare par leur nom les fichiers des deux panneaux.

![La boîte Comparer les répertoires : ce qu'il faut comparer, et ce qu'il faut faire des fichiers qui diffèrent](shots/compare-directories.svg)

- *Comparer la taille*, *Comparer la date*, *Comparer les attributs* et *Comparer le contenu* déterminent ce qui
  fait que deux fichiers de même nom sont considérés comme identiques. Seul *Comparer le contenu* lit les fichiers,
  et prend plus de temps.
- *Sélectionner* marque, dans chaque panneau, les fichiers qui n'ont pas de correspondant dans l'autre. Copier les
  fichiers marqués d'un côté à l'autre met l'autre répertoire à jour.
- *Désélectionner* retire au contraire les marques de ces fichiers.
- *Fenêtre, récursif* compare les répertoires avec tout ce qu'ils contiennent, et ouvre la fenêtre de
  synchronisation.

## Synchroniser

La fenêtre de synchronisation liste chaque fichier qui n'existe que d'un côté ou qui diffère, le répertoire du
panneau gauche à gauche. Chaque ligne a une action : copier vers la droite, copier vers la gauche, supprimer, ou
ignorer. La fenêtre en propose une, et le menu *Synchroniser* la change pour la ligne sous le curseur ou pour toutes
les lignes à la fois.

![La fenêtre de synchronisation : trois fichiers qui diffèrent, chacun avec le sens dans lequel il serait copié, et les tailles et dates des deux côtés](shots/synchronize.svg)

- *Synchroniser*, `F5`, exécute les actions, après confirmation.
- *Comparer les fichiers*, `Enter` ou `F3`, affiche côte à côte les deux fichiers de la ligne.
- *Comparer à nouveau*, `Ctrl+R`, relit les deux répertoires.
- *Gauche seule*, *Droite seule*, *Différents* et *Identiques* choisissent les lignes affichées.
- *Arborescence*, `Ctrl+T`, présente les lignes sous forme d'arbre de répertoires.
- *Options* règle la façon dont les fichiers sont comparés, ainsi qu'un [masque de fichiers](panels.md#masques-de-fichiers)
  pour les fichiers pris en compte.

### Options

*Options* dans la fenêtre de synchronisation règle ce qui est comparé et comment. *OK* compare à nouveau les deux
répertoires.

- *Fichiers* choisit les fichiers pris en compte ; vide, tout est comparé. Les motifs sont séparés par `;`. Un `-`
  devant un motif exclut ses fichiers, et un `/` après un motif désigne des répertoires : `*.py;-.git/`.
- *Dates identiques* indique à quel point deux dates doivent être proches : *Exactement, à la seconde*, *À 2
  secondes près (FAT)* ou *À la minute près (FTP)*.
- *Ou décalées d'une heure exacte* considère aussi comme identiques deux dates séparées d'une heure, ce que produit
  un changement d'heure sur un disque FAT.
- *Asymétrique : la droite copie la gauche* propose de supprimer ce qui n'existe que du côté droit, et de copier
  vers la droite chaque fichier qui diffère, quel que soit le plus récent.

## Comparer les fichiers

*Fichier > Comparer les fichiers* affiche deux fichiers côte à côte en marquant leurs différences. Il prend les
deux fichiers marqués du panneau actif. Si aucun n'est marqué, il prend le fichier sous le curseur et le fichier de
même nom dans l'autre panneau ou, s'il n'y en a aucun de ce nom, le fichier sous le curseur de l'autre panneau.

![Deux versions d'un fichier côte à côte, les lignes modifiées et ajoutées marquées](shots/compare-files.svg)
