# Démineur

Le jeu du champ de mines : certaines cases du terrain cachent des mines. Découvrez toutes les cases qui ne sont pas
des mines ; une case découverte indique combien de mines la touchent. Découvrez une mine et la partie est perdue.
Choisissez `≡ > Jeux > Démineur`.

## Jouer

Votre première case n'est jamais une mine, et elle découvre une zone d'où partir. Une case sans mine autour d'elle
découvre aussi ses voisines. Marquez d'un drapeau une case dont vous êtes sûr ; le compteur au-dessus du terrain
affiche les mines restantes, moins vos drapeaux.

| Souris | Ce qu'elle fait |
|---|---|
| Bouton gauche | Découvre la case. Sur un nombre découvert dont tous les drapeaux sont posés, découvre toutes les autres cases autour |
| Bouton droit | Pose un drapeau sur une case ; une deuxième fois, un point d'interrogation (voir Réglages) ; une troisième fois, rien |
| Bouton du milieu | Découvre autour d'un nombre découvert, comme le fait le bouton gauche sur lui |

| Touche | Ce qu'elle fait |
|---|---|
| Flèches, `Home`, `End`, `PgUp`, `PgDn` | Déplacer le curseur |
| `Space`, `Enter` | Découvrir la case, ou autour d'un nombre découvert |
| `F`, `Ins` | Drapeau, point d'interrogation, rien |
| `F2` | Une nouvelle partie |
| `F4` | Les meilleurs temps |
| `F5` | Les réglages |
| `Esc` | Fermer la fenêtre |

L'horloge démarre à la première case et s'arrête tant que vous êtes dans une autre fenêtre.

## Meilleurs temps

Les dix meilleurs temps de chaque terrain sont gardés. Un temps assez bon pour la liste vous demande votre nom.

## Réglages

| Choix | Ce qu'il fait |
|---|---|
| Terrain | Débutant (9 × 9, 10 mines), Intermédiaire (16 × 16, 40 mines), Expert (30 × 16, 99 mines) ou Personnalisé |
| Largeur, Hauteur, Mines | Le terrain personnalisé : de 5 à 30 de large, de 5 à 16 de haut, au moins une mine et une case libre |
| Points d'interrogation | Un deuxième clic droit sur un drapeau en fait un point d'interrogation ; désactivé, il enlève le drapeau |

OK commence une nouvelle partie. Les réglages sont conservés dans `navigator.ini` sous `[plugin_mines]`.
