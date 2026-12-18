# Étiquettes

Le plugin d'étiquettes vous permet d'étiqueter des fichiers et des répertoires avec vos propres mots (« travail », « factures », « à lire ») et de les retrouver par étiquette. Ce sont les étiquettes qu'utilise Dolphin de KDE : elles sont conservées avec chaque fichier dans son attribut étendu `user.xdg.tags`, si bien qu'une étiquette posée dans Navigator apparaît dans Dolphin et inversement, et elles suivent le fichier lorsqu'il est copié ou déplacé sur un disque du même type.

## Voir les étiquettes

- Un nom étiqueté est suivi d'un `•` dans les panneaux.
- La boîte *Réglage des colonnes* (`Alt+K`) propose une colonne *Étiquettes* pour la vue détaillée, désactivée au départ, qui affiche les étiquettes de chaque fichier.
- `Alt+B` (ordre de tri) propose *par étiquettes* : les fichiers étiquetés d'abord, regroupés par étiquettes, puis ceux qui n'en ont pas.

## Étiqueter

Marquez les fichiers (ou placez le curseur sur l'un d'eux) et choisissez `Utilitaires > Plugins > Étiquettes > Étiqueter...`, ou *Étiquettes...* dans le menu contextuel du panneau (sous *Plugins*). La boîte affiche les étiquettes que tous les fichiers ont en commun, séparées par des virgules. Modifiez-les et appuyez sur `Enter` :

- une étiquette que vous ajoutez est ajoutée à chaque fichier marqué ;
- une étiquette que vous retirez est retirée de chaque fichier marqué ;
- les autres étiquettes de chaque fichier restent inchangées.

Vider la ligne retire les étiquettes communes. Une étiquette ne peut pas contenir de virgule.

Les étiquettes sont écrites comme le sont les attributs de fichier (`Alt+E`) : un plugin qui protège vos fichiers peut donc le refuser, et *Comme root* est proposé là où vous n'avez pas la permission. `Fichier > Annuler` (`Ctrl+Z`) remet les étiquettes comme elles étaient.

## Chercher par étiquette

`Utilitaires > Plugins > Étiquettes > Chercher par étiquette...` demande une étiquette et liste tous les fichiers et répertoires sous le répertoire du panneau qui la portent, quelle que soit la casse (`Red` trouve `red`). La liste est une liste de recherche : travaillez avec les fichiers comme dans n'importe quel panneau, et `..` vous ramène en arrière.

## Où les étiquettes fonctionnent

Uniquement sur les fichiers du disque de cet ordinateur, et seulement là où le système de fichiers conserve les attributs étendus. Les systèmes de fichiers habituels de Linux le font (ext4, Btrfs, XFS, et tmpfs sur les noyaux récents) ; les lecteurs FAT et exFAT non, ni certains partages réseau. Un fichier qui s'y trouve n'a tout simplement pas d'étiquettes. Les archives et les panneaux distants n'en ont pas non plus.
