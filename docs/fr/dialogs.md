# Boîtes de dialogue

Une boîte de dialogue garde le clavier jusqu'à ce que vous la fermiez.

## Touches dans une boîte de dialogue

| Touche | Action |
|---|---|
| `Tab`, `Shift+Tab` | Aller au contrôle suivant ou précédent |
| `Alt` et une lettre en surbrillance | Aller au contrôle qui porte cette lettre |
| `Enter` | Appuyer sur le bouton par défaut, celui marqué de flèches |
| `Esc` | Fermer la boîte sans rien faire |
| `Space` | Cocher une case, ou choisir un bouton radio |
| `Down` sur une ligne avec un `↓` à côté | Ouvrir l'historique de la ligne |
| `F1` | Afficher l'aide de cette boîte |

Dans une liste d'historique, `Enter` prend une entrée et `Del` l'oublie.

## Choisir un fichier

Plusieurs commandes demandent un fichier avec la même boîte : le nom sur une ligne, et en dessous les fichiers et
les répertoires de l'endroit examiné.

![La boîte Ouvrir un fichier : une ligne pour le nom, les répertoires à gauche et les fichiers à droite](shots/file-dialog.svg)

- *Nom* est le nom du fichier. Vous pouvez taper un chemin entier. Un nom contenant `*` ou `?`, ou le nom d'un
  répertoire, liste ces fichiers au lieu d'en choisir un.
- *Fichiers* liste les fichiers qui correspondent. Taper des lettres à cet endroit trouve un nom qui commence par
  elles.
- *Répertoires* liste les répertoires ; `Enter` sur l'un d'eux y entre.
- Le volet du bas affiche le chemin, ainsi que la taille et la date du fichier sous le curseur.
- *OK*, ou `Enter` sur un fichier, le choisit.

`Left` et `Right` passent d'une liste à l'autre et aux boutons.
