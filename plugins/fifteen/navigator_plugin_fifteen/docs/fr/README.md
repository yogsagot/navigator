# Jeu de taquin

Le casse-tête à carreaux coulissants : des carreaux numérotés dans un carré avec une case vide, à faire glisser pour
les remettre dans l'ordre, le 1 en haut à gauche et la case vide en bas à droite. Choisissez `≡ > Jeux > Taquin`.

## Jouer

- Une touche fléchée fait glisser dans la case vide le carreau voisin : `Left` déplace vers la gauche le carreau situé
  à droite de la case vide.
- Un clic sur n'importe quel carreau de la ligne ou de la colonne de la case vide le fait glisser, avec les carreaux
  entre lui et la case vide, d'une place chacun.
- Un carreau déjà à sa place est dessiné d'une autre couleur.

Les coups et le temps sont affichés au-dessus du plateau. L'horloge démarre au premier coup et s'arrête tant que vous
êtes dans une autre fenêtre. Tout mélange peut être résolu.

| Touche | Ce qu'elle fait |
|---|---|
| `F2` | Une nouvelle partie |
| `F4` | Les meilleurs scores |
| `F5` | Les réglages |
| `Esc` | Fermer la fenêtre |

Les mêmes se trouvent dans le menu *Jeu* de la fenêtre et dans son menu du clic droit.

## Meilleurs scores

Les dix meilleures parties de chaque taille de plateau sont gardées : le moins de coups d'abord, le temps à côté. Une
partie assez bonne pour la liste vous demande votre nom.

## Réglages

La taille du plateau : 3 × 3 (huit carreaux), 4 × 4 (le taquin classique à quinze), 5 × 5 ou 6 × 6. OK commence une
nouvelle partie de cette taille. Elle est conservée dans `navigator.ini` comme `size` sous `[plugin_fifteen]`.
