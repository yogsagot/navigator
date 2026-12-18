# Reversi

Un jeu de plateau pour deux camps, les noirs et les blancs. Jouez contre l'ordinateur, ou contre une autre personne
au même clavier. Choisissez `≡ > Jeux > Reversi`.

## Les règles

Chaque coup pose un pion de votre couleur sur une case vide de sorte qu'il enferme une ligne droite (horizontale,
verticale ou diagonale) de pions de l'autre camp entre lui et un autre de vos pions. Chaque pion enfermé est retourné
à votre couleur. Les noirs jouent en premier. Un camp sans coup possible passe ; quand aucun des deux camps ne peut
jouer, la partie est finie et le camp qui a le plus de pions gagne.

## Jouer

Les cases où vous pouvez jouer sont marquées d'un petit point.

| Touche | Ce qu'elle fait |
|---|---|
| Flèches | Déplacer le curseur |
| `Enter`, `Space` | Jouer sur la case du curseur |
| `Ctrl+Z`, `Alt+Backspace` | Annuler : contre l'ordinateur, jusqu'à votre dernier coup |
| `F2` | Nouveau : une nouvelle partie |
| `F4` | Votre bilan contre l'ordinateur |
| `F5` | Les réglages |
| `Esc` | Fermer la fenêtre |

Un clic sur une case y joue. Les pions de chaque camp sont comptés au-dessus du plateau. En dessous, la fenêtre
indique à qui c'est de jouer, sur quelle case l'ordinateur a joué, quand un camp passe et qui a gagné. Le dernier coup
de l'ordinateur est affiché sur une autre couleur.

## Record

Les parties que vous avez gagnées, perdues et faites nulles contre l'ordinateur sont gardées pour chaque niveau.

## Réglages

| Choix | Ce qu'il fait |
|---|---|
| Adversaire | L'ordinateur, ou Une autre personne (vous jouez à tour de rôle au clavier) |
| Niveau | Facile (regarde un coup en avant, et n'a pas toujours raison), Normal (trois coups en avant), Fort (réfléchit jusqu'à une seconde par coup, aussi loin qu'il peut aller) |
| Vous jouez | Noirs, qui jouent en premier, ou Blancs |

OK commence une nouvelle partie. Les réglages sont conservés dans `navigator.ini` sous `[plugin_reversi]`.
