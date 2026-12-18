# Sudoku

Remplissez la grille de sorte que chaque ligne, chaque colonne et chaque bloc de 3 × 3 contienne une fois chacun des
chiffres de 1 à 9. Choisissez `≡ > Jeux > Sudoku`. Chaque grille est créée à neuf et a exactement une solution.

## Jouer

| Touche | Ce qu'elle fait |
|---|---|
| Flèches | Déplacer le curseur (au-delà d'un bord, il repasse de l'autre côté) |
| `1`–`9` | Inscrire le chiffre ; le même chiffre une deuxième fois l'efface |
| `Del`, `Backspace`, `0` | Vider la case |
| `Ins`, `P` | Activer ou désactiver le Mode crayon : les chiffres deviennent alors des notes |
| `Alt+1`–`Alt+9` | Une note, dans l'un ou l'autre mode |
| `F3` | Un indice |
| `F6` | Vérifier |
| `Ctrl+Z`, `Alt+Backspace` / `Ctrl+Y` | Annuler / Rétablir |
| `F2` | Une nouvelle grille |
| `F4` | Les meilleurs temps |
| `F5` | Les réglages |
| `Esc` | Fermer la fenêtre |

Un clic choisit une case. Les chiffres donnés par la grille sont en gras et ne peuvent pas être modifiés. Un chiffre
qui entre en conflit avec un autre dans sa ligne, sa colonne ou son bloc s'affiche en rouge, et chaque case contenant
le chiffre sous le curseur est marquée.

**Notes** : de petits chiffres dans une case (trois au plus sont affichés ; la ligne sous la grille donne toutes celles
de la case sous le curseur). Inscrire un chiffre le retire des notes alentour.

**Indice** remplit une case et dit pourquoi : le seul chiffre qui y convient, ou la seule place restante pour un
chiffre dans sa ligne, sa colonne ou son bloc. **Vérifier** marque les cases mal remplies, jusqu'à votre prochain coup.

## Reprendre une grille

Fermez la fenêtre, ou quittez Navigator, avec une grille inachevée, et elle revient telle que vous l'avez laissée
(notes, temps et tout le reste) la prochaine fois que vous ouvrez Sudoku. `F2` en commence une nouvelle à la place.

## Meilleurs temps

Les dix meilleurs temps sont gardés pour chaque difficulté. Une grille résolue avec un indice n'est pas classée.

## Réglages

| Difficulté | Ce qu'il faut pour la résoudre |
|---|---|
| Facile | Seulement des cases où un seul chiffre convient ; au moins 36 chiffres donnés |
| Moyen | Aussi des chiffres qui n'ont plus qu'une place dans une ligne, une colonne ou un bloc |
| Difficile | Plus que cela : paires, chaînes, ou essai d'un chiffre |

OK crée une nouvelle grille. La difficulté est conservée dans `navigator.ini` comme `difficulty` sous
`[plugin_sudoku]`.
