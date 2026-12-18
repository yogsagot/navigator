# Musique

Le plugin music lit les balises de vos morceaux (MP3, FLAC, Ogg, Opus, M4A et d'autres), les affiche dans les panneaux, renomme les morceaux d'après elles et les modifie.

## Dans les panneaux

La boîte *Réglage des colonnes* (`Alt+K`) propose, pour la vue détaillée, *Artiste*, *Album*, *Titre*, *Piste* (`3/12`) et *Durée* (`3:45`), toutes désactivées au départ. `Alt+B` (ordre de tri) propose *par album et piste* : par artiste de l'album, album, disque et piste, dans l'ordre où l'album se joue.

Les morceaux ne sont lus que tant que l'une de ces colonnes est affichée, ou que le panneau est trié par album : un répertoire où vous ne les utilisez pas ne coûte donc rien.

## Renommer selon les balises

Marquez des morceaux et choisissez `Utilitaires > Plugins > Balises musicales > Renommer selon les balises...` (aussi dans `Fichier > Outils de renommage`). Cela ouvre la fenêtre de renommage multiple (`Alt+A`) avec les balises de chaque morceau comme champs du masque du nom, en commençant par `[F:track] - [F:title]` : `track01.mp3` devient `01 - Hells Bells.mp3`. Modifiez le masque à votre guise :

| Champ | Ce qu'il insère |
|---|---|
| `[F:artist]`, `[F:albumartist]` | L'artiste, l'artiste de l'album |
| `[F:album]`, `[F:title]`, `[F:genre]` | L'album, le titre du morceau, son genre |
| `[F:track]`, `[F:disc]` | Le numéro de piste, sur deux chiffres (`03`) ; le numéro du disque |
| `[F:year]` | L'année |

Un `/` dans une balise (`AC/DC`) devient `_`, et un morceau sans une balise laisse ce champ vide. Tout ce que fait la fenêtre est là : l'aperçu de chaque nouveau nom, les vérifications et `Ctrl+Z`.

## Modifier les balises

`Utilitaires > Plugins > Balises musicales > Modifier les balises...`, ou *Musique : modifier les balises...* dans le menu contextuel d'un morceau (sous *Plugins*), affiche le titre, l'artiste, l'album, l'artiste de l'album, l'année, la piste, le disque et le genre. Avec plusieurs morceaux marqués, un champ affiche ce qu'ils ont tous en commun, et reste vide là où ils diffèrent : seuls les champs que vous modifiez sont écrits, dans chaque morceau marqué. Vider un champ qu'ils avaient tous supprime cette balise.

Les morceaux sont écrits dans un thread à part, avec une fenêtre de progression quand ils sont nombreux. `Fichier > Annuler` (`Ctrl+Z`) remet les anciennes balises.

Le plugin a besoin du paquet Python `mutagen` ; sans lui, les commandes sont grisées et le disent.
