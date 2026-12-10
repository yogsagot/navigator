# Lancer Navigator

La commande est `nav` :

```sh
nav [LEFT] [RIGHT] [options]
```

`LEFT` et `RIGHT` sont les répertoires sur lesquels s'ouvrent les deux panneaux. Avec un seul, les deux panneaux s'y
ouvrent ; sans aucun, les deux s'ouvrent sur le répertoire courant. L'un ou l'autre peut être l'adresse d'un endroit
autre que le disque, comme `sftp://user@host/dir` ou `trash:///`, ou une adresse qu'ajoute une [extension](plugins.md), comme
`ftp://host/` ; voir [Endroits autres que le disque](drives.md).

Une option donnée sur la ligne de commande ne vaut que pour cette session. Elle l'emporte sur les
[réglages](settings.md) et n'y est jamais réécrite.

## Fichiers et emplacements

| Option | Effet |
|---|---|
| `-e FILE`, `--edit FILE` | Ouvre le fichier dans l'[éditeur](editor.md) au démarrage. Donnez-la plusieurs fois pour plusieurs fichiers. Un nom qui n'existe pas encore est créé à l'enregistrement |
| `--config PATH` | Lit et enregistre les réglages dans un autre fichier que `~/.config/navigator/navigator.ini` |
| `--database PATH` | Conserve les historiques et les signets dans un autre fichier que `~/.local/state/navigator/navigator.db` |
| `--version` | Affiche la version et quelle copie de Navigator est installée, puis quitte |

Les fichiers placés à côté de `navigator.ini` -- le [menu utilisateur et les associations de
fichiers](user-menu.md), les raccourcis clavier, les palettes -- ne suivent pas `--config` : ils restent dans
`~/.config/navigator`.

## Couleurs et caractères

| Option | Effet |
|---|---|
| `--theme NAME` | Utilise un autre jeu de couleurs |
| `--list-themes` | Affiche les noms des jeux de couleurs, puis quitte |
| `--palette dos` | Affiche chaque couleur comme la carte VGA de DOS Navigator l'affichait, quel que soit le jeu de couleurs propre du terminal |
| `--palette terminal` | Laisse les seize couleurs au jeu de couleurs propre du terminal |
| `--reprogram-palette` | Règle les seize couleurs du terminal sur celles de DOS pendant que Navigator s'exécute, pour un terminal auquel on ne peut pas donner de couleurs autrement |
| `--colors DEPTH` | Combien de couleurs le terminal affiche : `mono`, `8`, `16`, `256` ou `truecolor`. `auto` se fonde sur `$COLORTERM` et `$TERM` |
| `--glyphs SET` | Quels caractères la police du terminal dessine : `ascii` dessine les cadres avec `+` et `-`, `unicode` dessine des boîtes, `nerd` ajoute une icône à côté de chaque nom de fichier pour une Nerd Font. `auto` devine |
| `--marks LOOK` | L'aspect des cases à cocher et des boutons radio : `dos` donne `[X]` et `(•)`, `brackets` donne `[✓]` et `(●)`, `boxes` n'a pas de crochets |
| `--charset NAME` | Le jeu de caractères d'un terminal qui n'est pas en UTF-8, comme `koi8-r`, `cp866` ou `iso8859-2`. Sans elle, celui de la locale est utilisé |
| `--graphics HOW` | Comment la visionneuse dessine une image : `kitty`, `sixel`, ou `none` pour afficher ses octets. Sans elle, le terminal est interrogé |
| `--no-dim-modal` | Laisse ce qui se trouve derrière une boîte de dialogue en pleines couleurs, plutôt qu'estompé ; `--dim-modal` rétablit l'estompage |

[Touches et couleurs](customizing.md#couleurs) en dit plus sur les thèmes.

## Langue et sens d'écriture

| Option | Effet |
|---|---|
| `--language CODE` | La langue des libellés et des messages, comme `lv`, `ru`, `ja` ou `en`. Sans elle, la *Langue* des réglages est utilisée, sinon `$LANG` |
| `--direction auto` | Met l'écran en miroir quand la langue s'écrit de droite à gauche, comme l'hébreu ou l'arabe. Sans l'option, le *Sens du texte* des réglages est utilisé, qui vaut au départ cette valeur |
| `--direction rtl` | Met l'écran en miroir quelle que soit la langue, pour qu'il se lise de droite à gauche |
| `--direction ltr` | Ne met jamais l'écran en miroir |
| `--bidi app` | Navigator dispose lui-même le texte de droite à gauche avant de l'envoyer. Sans l'option, le terminal est reconnu et la bonne méthode choisie |
| `--bidi words` | Chaque mot de droite à gauche est envoyé inversé, pour un terminal comme kitty qui le retourne à nouveau |

Les mêmes choix figurent sur la page [Interface](settings.md#interface) des réglages.

## En cas de problème

| Option | Effet |
|---|---|
| `--on-error dialog` | Une erreur inattendue affiche une boîte avec ses détails, et vous pouvez continuer |
| `--on-error crash` | Une erreur inattendue quitte Navigator et affiche ses détails |

Dans les deux cas, l'erreur est ajoutée à `errors.log`, à côté de la base de données : dans
`~/.local/state/navigator`, ou dans le répertoire que désigne `--database`. La page [Système](settings.md#système) des
réglages offre le même choix.

## Dans Navigator

Taper `nav` sur la ligne de commande de Navigator lui-même ne lance pas une deuxième copie : un message indique que
Navigator est déjà en cours d'exécution et que `Ctrl+O` y ramène.
