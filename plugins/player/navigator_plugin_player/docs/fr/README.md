# Lecteur

Le plugin player joue de la musique en arrière-plan pendant que vous travaillez : sélectionnez des morceaux ou des
répertoires entiers dans un panneau et lancez leur lecture, et une petite fenêtre affiche la file. Il utilise
[mpv](https://mpv.io), qui doit être installé (paquet `mpv`) ; sans lui, les commandes sont grisées et le disent.

## Lecture

`Utilitaires > Plugins > File de lecture`, ou le menu contextuel (sous *Plugins*) d'un fichier son ou d'un répertoire :

| Commande | Ce qu'elle fait |
|---|---|
| *Lire la sélection* | Lit les fichiers sélectionnés (ou celui sous le curseur) tout de suite, à la place de ce qui était en file |
| *Ajouter à la file* | Les ajoute après ce qui est en file ; les lit si rien n'est en cours de lecture |
| *Afficher le lecteur* | Ouvre la fenêtre de la file |
| *Arrêter* | Arrête la lecture et vide la file |

Un répertoire est lu en entier, avec tout ce qu'il contient. Les listes de lecture (`.m3u`, `.pls`, `.cue`) sont lues
comme la liste qu'elles sont.

## Le lecteur

La fenêtre affiche ce qui est lu, où en est la lecture, le volume et la file (`▶` marque la piste en cours). La fermer
laisse la musique jouer ; *Afficher le lecteur* la rouvre. Ses touches :

| Touche | Ce qu'elle fait |
|---|---|
| `Space` | Pause, ou reprise de la lecture |
| `Enter` | Lire la piste sous le curseur |
| `Ctrl+Right` / `Ctrl+Left` | Piste suivante / précédente |
| `Right` / `Left` | Avancer / reculer (5 secondes) |
| `Gray +` / `Gray -` | Monter / baisser le volume |
| `Ins` | Ajouter la sélection du panneau à la file |
| `Del` | Retirer de la file la piste sous le curseur |

Les mêmes se trouvent dans le menu *Lecteur* de la fenêtre et peuvent être réaffectées dans
`Options > Configuration > Raccourcis clavier`.

## Quand Navigator se ferme

La musique s'arrête. Avec `stop_on_exit` désactivé, elle continue de jouer, et le Navigator suivant reprend la même
file.

## Réglages

Dans `navigator.ini`, sous `[plugin_player]` :

| Réglage | Ce qu'il fait |
|---|---|
| `enter_plays` | `Enter` sur un fichier son le lit, au lieu de ce que dit `extensions.ini` (désactivé au départ) |
| `stop_on_exit` | La musique s'arrête quand Navigator se ferme (activé au départ) |
| `mpv_options` | Les options avec lesquelles mpv est lancé (`--no-video` au départ : le son seulement) |
| `seek_seconds` | De combien `Left` et `Right` avancent ou reculent (5) |
