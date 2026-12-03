# Arborescences

Un arbre affiche les répertoires, avec ceux qu'ils contiennent en retrait au-dessous.

| Touche | Action |
|---|---|
| `Up`, `Down` | Déplacer le curseur |
| `Right` | Ouvrir le répertoire et y entrer |
| `Left` | Aller au répertoire qui le contient |
| `+`, `-` ou `Space` | Ouvrir ou fermer le répertoire |
| `*` | Ouvrir tous les répertoires |
| `Enter` | Choisir le répertoire |
| `Ctrl+S` | Rechercher : tapez le début d'un nom ; `/` poursuit dans le répertoire trouvé |

Un arbre affiche les répertoires cachés quand le panneau les affiche (`Ctrl+H`).

## L'arbre à côté d'un panneau

`Ctrl+T` met un arbre à la place du panneau qui n'est pas actif. Il suit le panneau actif, et le panneau le suit :
poser le curseur sur un répertoire de l'arbre affiche ce répertoire dans le panneau. Si *Changement auto de
répertoire* est décoché sur la page [Panneaux](settings.md#panneaux-de-fichiers) des réglages, seule `Enter` le fait.

![L'arborescence à la place d'un panneau, avec le chemin du répertoire et le nombre de ses fichiers en dessous](shots/tree-panel.svg)

## Changer de répertoire

`Alt+T` ouvre un arbre dans une boîte pour y choisir le répertoire du panneau actif. *Créer* crée un répertoire
sous le curseur, et *Rafraîchir* relit l'arbre.

![La boîte Choisir un répertoire : l'arbre à gauche avec le curseur sur src, et ses boutons à droite](shots/change-directory.svg)

## La fenêtre d'arborescence

![La fenêtre Arborescence : les répertoires du projet, src ouvert et sous le curseur, et en bas le nombre de ses fichiers et leur taille](shots/tree-window.svg)

*Disque > Arborescence* ouvre l'arbre dans une fenêtre à lui sur le bureau, qui reste ouverte pendant que vous
travaillez ailleurs. `Enter` sur un répertoire y envoie le panneau actif du gestionnaire de fichiers actif. La
fenêtre a son propre menu *Arbore*, avec *Rafraîchir* (`Ctrl+R`), *Recherche rapide* (`Ctrl+S`) et *Fermer* ;
`Esc` la ferme aussi.

## Tailles des répertoires

*Disque > Tailles des répertoires* mesure le répertoire du panneau actif et liste son contenu par taille, pour
voir ce qui occupe la place.

![La fenêtre Tailles des répertoires : la taille de chaque entrée, sa part sous forme de barre, et le nombre d'entrées qu'elle contient, la plus grande d'abord](shots/directory-sizes.svg)

| Touche | Action |
|---|---|
| `Enter`, `Right` | Entrer dans un répertoire |
| `Backspace`, `Left` | En ressortir |
| `Ctrl+N`, `Ctrl+S`, `Ctrl+E` | Trier par nom, par taille, par nombre d'entrées ; une seconde fois inverse l'ordre |
| `Ctrl+A` | Basculer entre la taille du contenu et la place occupée sur le disque |
| `F8`, `Del` | Supprimer, comme dans un panneau |
| `Ctrl+R` | Mesurer à nouveau |
