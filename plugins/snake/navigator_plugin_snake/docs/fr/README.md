# Serpent

Guidez un serpent sur un terrain jusqu'à sa nourriture. Chaque bouchée l'allonge d'un cran et marque des points ;
heurter le mur ou se heurter lui-même met fin à la partie. Choisissez `≡ > Jeux > Serpent`.

## Jouer

Le jeu attend la première flèche. Ensuite le serpent continue dans la direction où il a été tourné en dernier :

| Touche | Ce qu'elle fait |
|---|---|
| Flèches | Tourner. Deux virages rapides sont gardés tous les deux, si bien qu'un demi-tour serré fonctionne ; tourner droit en arrière est ignoré |
| `Space`, `F3` | Pause, ou reprendre (une flèche reprend aussi) |
| `F2` | Nouveau : une nouvelle partie |
| `F4` | Les meilleurs scores |
| `F5` | Les réglages |
| `Esc` | Fermer la fenêtre |

Le jeu se met de lui-même en pause chaque fois que vous passez à une autre fenêtre. Le score, la longueur du serpent,
la vitesse et le record jusqu'ici sont affichés au-dessus du terrain. Remplissez tout le terrain et vous gagnez.

## Points

Une bouchée marque la vitesse (de 1 à 9), le double avec les murs : les parties plus rapides et plus difficiles
marquent davantage.

## Meilleurs scores

Les dix meilleures parties sont gardées, avec murs et sans murs séparément. Une partie assez bonne pour la liste vous
demande votre nom.

## Réglages

| Choix | Ce qu'il fait |
|---|---|
| Vitesse | De 1 (la plus lente) à 9 |
| Murs | Activés : le bord du terrain met fin à la partie. Désactivés : le serpent ressort de l'autre côté (et marque moitié moins) |

OK commence une nouvelle partie. Les deux sont conservés dans `navigator.ini` sous `[plugin_snake]` (`speed`,
`walls`).
