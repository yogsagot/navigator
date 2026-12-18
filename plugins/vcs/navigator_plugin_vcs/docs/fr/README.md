# Gestion de versions

Le plugin de gestion de versions marque les fichiers dans les panneaux pour les copies de travail Mercurial, Subversion
et Jujutsu, comme le plugin git les marque pour git. Dans un répertoire d'une copie de travail, chaque entrée modifiée
reçoit une lettre après son nom, dans les couleurs des entrées *VCS* de `Options > Couleurs` :

| Lettre | Signification |
|---|---|
| `M` | Modifié |
| `A` | Ajouté |
| `D` | Supprimé, ou absent du disque |
| `R` | Renommé, ou remplacé |
| `U` | En conflit |
| `?` | Non suivi (Mercurial et Subversion ; Jujutsu suit chaque fichier) |
| `!` | Ignoré, quand les réglages le demandent |

Un répertoire prend la lettre la plus forte de ce qui a changé en dessous, si bien que vous pouvez suivre un changement
de haut en bas.

Les lettres sont lues en lançant `hg status`, `svn status` ou `jj diff --summary` en arrière-plan quand le panneau lit
son répertoire : le panneau ne les attend pas, et elles apparaissent un instant plus tard. Elles sont relues chaque fois
que le panneau l'est (`Ctrl+R`, après une copie, à l'enregistrement d'un fichier). Rien n'est écrit dans la copie de
travail, et rien n'est demandé à un serveur : l'état de Subversion est celui de la seule copie de travail. Jujutsu
enregistre d'abord les changements de la copie de travail, comme le fait chaque commande `jj`.

La commande de chaque type doit être installée (`hg`, `svn`, `jj`) ; sans elle, les copies de travail de ce type
n'affichent tout simplement aucune lettre.

## Jujutsu et git ensemble

Un dépôt Jujutsu créé avec `jj git init --colocate` est aussi un dépôt git, et les lettres du plugin git s'y affichent.
Le plugin laisse un tel dépôt à git, sauf si *colocated_jj* est activé : la lettre de Jujutsu est alors affichée elle
aussi, à gauche de celle de git.

## Réglages

Dans `navigator.ini`, sous `[plugin_vcs]` :

| Réglage | Ce qu'il fait |
|---|---|
| `mercurial`, `subversion`, `jujutsu` | Chaque type activé ou désactivé (tous activés au départ) |
| `colocated_jj` | Les lettres de Jujutsu dans un dépôt qui est aussi un dépôt git (désactivé au départ) |
| `show_ignored` | Marquer les fichiers ignorés avec `!` (désactivé au départ : c'est plus lent dans les grandes copies de travail) |
