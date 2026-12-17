# Git

Le plugin git apporte git dans Navigator : l'état de chaque fichier et la branche dans les panneaux, ainsi que les
outils git de PyCharm -- l'historique d'un dépôt avec ses branches, une fenêtre pour indexer et valider les
modifications, et la boîte des branches. Il travaille sur le dépôt où se trouve le panneau actif et lance lui-même la
commande `git` : il lui faut donc git installé, et rien d'autre.

| Commande | Touche | Ce qu'elle ouvre |
|---|---|---|
| `Utilitaires > Plugins > Git > Journal` | `Ctrl+Shift+G` | [Le Journal](#le-journal) |
| `Utilitaires > Plugins > Git > Commit...` | `Alt+Shift+G` | [La fenêtre Commit](#la-fenêtre-commit) |
| `Utilitaires > Plugins > Git > Branches...` | `Ctrl+Shift+B` | [Branches](#branches) |

Une touche déjà utilisée par un autre plugin ou par vos propres raccourcis clavier est laissée libre ;
`Options > Configuration > Raccourcis clavier` liste les touches des fenêtres sous *Historique Git* et *Commit Git*.
Hors d'un dépôt, les commandes sont grisées et le menu dit pourquoi. Le menu contextuel d'un fichier dans un panneau
propose (sous *Plugins*) *Git : historique de ce fichier*, qui ouvre le Journal de ce seul fichier.

## Le Journal

Les branches sont à gauche : *Toutes les branches*, celle qui est extraite (*HEAD*), les locales, les distantes
regroupées par dépôt distant, et les étiquettes. `Enter` sur l'une d'elles affiche son historique.

Les commits sont à droite, du plus récent au plus ancien, chacun avec le graphe des commits, les branches et étiquettes
qui le désignent, son sujet, son auteur, sa date et son hash abrégé. Ce que vous tapez va dans la ligne *Filtre*
au-dessus d'eux, qui garde les commits dont le sujet, l'auteur ou le hash contient chacun des mots tapés. Le Journal lit
autant de commits que l'indique `Options > Réglages > Git` (1000 au départ).

Sous les commits figurent celui qui est sous le curseur (son hash, son auteur, sa date et tout son message) et les
fichiers qu'il a modifiés. `Enter` ou `F3` sur un fichier l'affiche à côté de sa version d'avant le commit.

| Touche | Ce qu'elle fait |
|---|---|
| `Tab`, `Shift+Tab` | Passer des branches aux commits et aux fichiers |
| `Enter` | Sur une branche, afficher son historique ; sur un commit, aller à ses fichiers ; sur un fichier, afficher ses modifications |
| `F3` | Le fichier sous le curseur à côté de sa version d'avant le commit |
| `Ctrl+A` | L'historique de toutes les branches |
| `Ctrl+R` | Relire le dépôt |
| `Esc` | Fermer la fenêtre |

## La fenêtre Commit

Les modifications de l'arbre de travail, sous *Conflits*, *Indexés*, *Modifications* et *Non suivis*, chaque fichier
avec la lettre que lui donnent les panneaux : `M` modifié, `A` ajouté, `D` supprimé, `R` renommé, `?` non suivi, `U` en
conflit. Un fichier modifié à la fois dans ce qui est indexé et après apparaît deux fois.

| Touche | Ce qu'elle fait |
|---|---|
| `Space`, `Ins` | Indexer le fichier sous le curseur, ou le retirer de l'index s'il y est ; sur l'en-tête d'un groupe, tout le groupe. Indexer un fichier en conflit le marque comme résolu |
| `Gray +`, `Gray -` | Indexer toutes les modifications, tout retirer de l'index |
| `Enter`, `F3` | Le fichier à côté de son autre version : un fichier indexé à côté de celle de HEAD, les autres à côté de celle de l'index |
| `F4` | Éditer le fichier |
| `Ctrl+Enter` | Valider (commit) |
| `Ctrl+R` | Relire l'arbre de travail |

Écrivez le message dans la ligne *Message*, ou tout le message dans l'éditeur de Navigator avec *Message...* :
enregistrez-le là, et la fenêtre le reprend. Cochez *Amender* pour modifier le dernier commit au lieu d'en créer un
nouveau ; un message vide est alors rempli avec celui du dernier commit. *Commit* reste grisé tant que rien n'est indexé
et qu'il n'y a pas de message. *Annuler...* annule, après confirmation, les modifications du fichier sous le curseur (ou
de tout un groupe, sur son en-tête) ; les fichiers que git ne suit pas ne sont pas touchés.

La fenêtre relit l'arbre de travail chaque fois que Navigator enregistre un fichier ou termine une copie, un
déplacement ou une suppression.

D'autres plugins peuvent ajouter au menu *Git* de la fenêtre d'autres façons d'écrire le message : *Suggérer un message
(Assistant)...* du plugin assistant en écrit un d'après ce qui est indexé.

## Branches

Une boîte des branches : celle qui est extraite en est le titre, puis viennent *Nouvelle branche...*, *Extraire une
étiquette ou une révision...*, les branches locales et les distantes. Choisir une branche ouvre ce qu'on peut en faire :

- *Extraire* bascule sur elle. Une branche distante est extraite comme nouvelle branche locale qui la suit.
- *Nouvelle branche depuis...* crée une branche qui part de là et l'extrait.
- *Fusionner dans la courante* la fusionne dans la branche extraite. Quand la fusion s'arrête sur des conflits, une
  boîte le signale : résolvez-les, indexez les fichiers dans la fenêtre Commit et validez.
- *Renommer...* renomme une branche locale.
- *Supprimer* supprime une branche locale après confirmation. Une branche dont les commits ne sont sur aucune autre
  n'est supprimée qu'après une seconde question.

Quand git refuse (par exemple parce que des modifications de l'arbre de travail seraient écrasées par l'extraction), son
propre message est affiché. Après chaque changement, les panneaux et les fenêtres ouvertes du plugin relisent le dépôt.

## L'état dans les panneaux

Dans un arbre de travail git, chaque fichier et répertoire listé par un panneau se termine par une lettre, dans les
couleurs des entrées *VCS* de `Options > Couleurs` :

| Lettre | Signification |
|---|---|
| `M` | Modifié |
| `A` | Ajouté (indexé) |
| `D` | Supprimé |
| `R` | Renommé ou copié |
| `?` | Non suivi |
| `!` | Ignoré |
| `U` | Non fusionné : un conflit à résoudre |

Un répertoire prend la lettre la plus forte de ce qui a changé en dessous (`U`, puis `M`, `D`, `R`, `A`, `?`) ; un
fichier ignoré ne dit rien de son répertoire. Le titre du panneau nomme la branche, avec son avance et son retard sur sa
branche amont (`main ↑2↓1` ; un HEAD détaché montre son commit), et l'infobulle du titre dit la même chose en mots. La
branche s'efface avant que le chemin ne soit coupé au point de devenir illisible.

Git est lu après chaque listage, dans le fil d'exécution propre au plugin, si bien qu'un `git status` lent ne bloque
jamais un panneau. Avec *Rafraîchir les panneaux auto.* activé (`Options > Gestionnaire de fichiers > Réglages`), un `git add` ou
un `git commit` fait en dehors de Navigator est vu aussitôt. Seul le disque local est lu, jamais une archive ni une
liste *Recherche :*.

## Réglages

`Options > Réglages > Git` :

| Réglage | Ce qu'il fait |
|---|---|
| *Commits lus à la fois* | Combien de commits le Journal lit |
| *Dessiner le graphe des commits* | Le graphe à côté des sujets |
| *Ouvrir l'historique sur toutes les branches* | Le Journal s'ouvre sur l'historique de toutes les branches, sinon sur la branche extraite |
| *État Git* | La lettre de chaque fichier et la branche dans les panneaux ([L'état dans les panneaux](#létat-dans-les-panneaux)) |
