# Solitaire Klondike

Le jeu de patience pour un joueur. Choisissez `≡ > Jeux > Solitaire Klondike`.

## Les règles

Le jeu de cartes est distribué en sept colonnes, la dernière carte de chacune face visible ; le reste forme le talon,
en haut à gauche. Montez les 52 cartes sur les quatre fondations, en haut à droite : chacune commence par un As et se
construit en montant dans une seule famille jusqu'au Roi.

- Dans les colonnes, une carte se pose sur une carte d'un rang de plus et de l'autre couleur (un 7 rouge sur un 8
  noir). Une suite construite ainsi se déplace d'un bloc.
- Une colonne vide n'accepte qu'un Roi (avec ce qui est construit dessus).
- Quand les cartes visibles d'une colonne sont déplacées, la carte qui était dessous se retourne.
- Le talon distribue sur le rebut à côté de lui, une carte à la fois ou trois (voir Réglages) ; seule la carte du
  dessus du rebut peut être jouée. Quand le talon est vide, il reprend le rebut et distribue à nouveau.

## Jouer

À la souris : cliquez sur une carte pour la prendre, avec les cartes posées dessus ; cliquez sur une pile pour les y
poser. Un clic sur le talon pioche. Un double clic envoie une carte sur sa fondation.

| Touche | Ce qu'elle fait |
|---|---|
| `Left`, `Right` | Déplacer le curseur de pile en pile |
| `1`–`7` | Aller à cette colonne |
| `Up`, `Down` | Dans une colonne, choisir la carte à prendre (et avec elle celles qui sont en dessous) |
| `Enter` | Prendre, ou poser sur la pile du curseur |
| `Esc` | Remettre en place ce que vous avez pris (si rien n'est pris : fermer la fenêtre) |
| `Space` | Piocher dans le talon |
| `F`, `Ins` | Envoyer la carte du curseur sur sa fondation |
| `Ctrl+Z`, `Alt+Backspace` | Annuler |
| `F3` | Poser le reste : une fois toutes les cartes face visible, tout ce qui reste monte tout seul |
| `F2` | Une nouvelle donne |
| `F4` | Les résultats |
| `F5` | Les réglages |

Ce que vous avez pris est affiché en jaune. Les cartes face cachée d'une colonne sont repliées en une seule carte qui
porte leur nombre. Les coups et le temps sont affichés au-dessus de la table ; l'horloge démarre à votre premier coup
et s'arrête tant que vous êtes dans une autre fenêtre.

## Record

Pour chaque façon de piocher : les donnes jouées et gagnées, la victoire la plus rapide et la victoire en le moins de
coups. Une donne compte comme jouée dès que vous y avez joué un coup.

## Réglages

*Pioche* : *Une carte à la fois* ou *Trois cartes à la fois (plus dur)*. OK redistribue. Le réglage est conservé dans
`navigator.ini` comme `draw` sous `[plugin_klondike]`.
