# Projets

![Un projet : l'arbre de son dossier à gauche, deux fichiers dans des onglets, et le texte du second](shots/project.svg)

*Fichier > Projets > Ouvrir* choisit un dossier dans un [arbre](../trees.md#changer-de-répertoire) et l'ouvre comme projet :
une fenêtre d'éditeur avec les fichiers du dossier dans un arbre à gauche et un onglet par fichier ouvert au-dessus du
texte. Le dossier peut être sur le disque ou partout où un panneau peut aller, comme un serveur SFTP, une archive ou
un conteneur ; un fichier d'un autre lecteur est récupéré puis renvoyé quand vous l'enregistrez, comme le fait `F4`
à cet endroit.

| Touche ou souris | Effet |
|---|---|
| `Enter` ou un double clic sur un fichier de l'arbre | L'ouvrir dans un onglet, ou amener son onglet au premier plan |
| `Enter` sur un répertoire, `+`, `-` | Ouvrir ou fermer la branche |
| `Alt+F1` | Passer de l'arbre au texte et inversement |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | L'onglet suivant, le précédent |
| Un clic sur un onglet | Afficher son fichier |
| Un clic sur le `×` d'un onglet | Le fermer ; il demande d'abord si le texte a été modifié |
| Faire glisser un onglet | Le déplacer le long de la bande |
| Un clic droit sur un onglet | *Fermer*, *Tout fermer*, *Fermer les autres* |
| Faire glisser la ligne entre l'arbre et le texte | Élargir ou rétrécir l'arbre ; un double clic le remet en place |
| `Ctrl+R`, `Ctrl+H` dans l'arbre | Relire l'arbre ; afficher ou masquer les fichiers commençant par un point |

Chaque onglet garde son propre curseur, son bloc, ses repères et son historique d'annulation, et `F2`, la recherche
et le menu *Éditeur* agissent sur l'onglet affiché. `Ctrl+F2` enregistre chaque onglet modifié. Fermer la fenêtre
pose la question pour chaque fichier modifié tour à tour.

*Fichier > Projets > Liste* liste les projets ouverts auparavant, du plus récent au plus ancien, comme le fait la
liste des fichiers modifiés auparavant (`Space` en épingle un, `Delete` l'oublie). Un projet se rouvre tel que vous
l'avez laissé : ses onglets, celui affiché, la position dans chaque fichier, la largeur de l'arbre et ses branches
ouvertes. Les cinq derniers projets ouverts sont aussi listés à la fin du menu *Projets* lui-même, numérotés de `1` à
`5`.
