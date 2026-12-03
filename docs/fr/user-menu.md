# Le menu utilisateur et les associations de fichiers

## Le menu utilisateur

`F2` ouvre un menu de vos propres commandes. Navigator cherche un fichier nommé `.navigator-menu.ini` dans le
répertoire du panneau et dans chacun des répertoires au-dessus ; c'est le menu *local*. Quand il n'y en a pas, il
utilise le menu *global*, `menu.ini` dans le répertoire de configuration de Navigator.

![Le menu utilisateur fourni avec Navigator : quatre commandes et cinq sous-menus](shots/user-menu.svg)

Dans le menu, `F2` bascule entre le menu local et le menu global, et `F4` ouvre dans l'éditeur celui qui est
affiché. *Options > Menu global* et *Menu local* les modifient aussi.

### Écrire un menu

```ini
# A comment
~S~how the file = less !.!

[Archive]
~P~ack this file = tar czf !.tar.gz !.!
-
~L~ist = tar tf !.!
```

- `Caption = command` est un élément. Les lignes indentées en dessous sont d'autres commandes du même élément.
- `[Name]` commence un sous-menu, et `[Name/Inner]` un sous-menu à l'intérieur de celui-ci.
- Une ligne ne contenant que `-` est un séparateur.
- `~` devant une lettre en fait la touche d'accès de l'élément. Un libellé qui commence par `F1` à `F12` suivi d'une
  espace est choisi par cette touche.

Ces signes représentent le fichier sous le curseur dans le panneau actif :

| Vous écrivez | Cela devient |
|---|---|
| `!` | Le nom sans son extension |
| `.!` | L'extension, avec son point |
| `!.!` | Le nom complet |
| `!\` | Le répertoire, terminé par `/` |
| `!/` | Le répertoire, sans le `/` final |
| `!!` | Un `!` |

Les mêmes avec `$` à la place de `!` représentent le fichier de l'autre panneau ; écrivez donc `$$` pour un `$` à
vous. `%1` est un fichier qui liste les noms marqués du panneau actif, et `%2` ceux de l'autre panneau.

`%3` à `%9` sont des mots qui vous sont demandés quand l'élément s'exécute. Une ligne `<Title` donne un titre à la
question, et `<=text` fournit une réponse de départ.

Les noms sont mis entre guillemets pour le shell là où c'est nécessaire ; ne les entourez donc pas de guillemets. Les
commandes s'exécutent dans le shell de la console, comme si vous les aviez tapées.

## Associations de fichiers

Cinq autres fichiers du répertoire de configuration indiquent comment chaque type de fichier est traité. Chacun a
une section par masque de fichiers.

| Fichier | Ce qu'il décide | Modifié depuis |
|---|---|---|
| `extensions.ini` | Ce que `Enter` exécute pour un fichier | *Options > Fichier des extensions* |
| `viewers.ini` | Ce que `F3` exécute à la place de la visionneuse | *Options > Visionneuses* |
| `editors.ini` | Ce que `F4` exécute à la place de l'éditeur | *Options > Éditeurs* |
| `quickrun.ini` | Ce que `Ctrl+Shift+F1` à `Ctrl+Shift+F10` exécutent | *Options > Fichier Quick run* |
| `highlight.ini` | Comment l'éditeur et la visionneuse colorent un fichier, et les options de l'éditeur pour celui-ci | *Options > Fichier de coloration* |

`Alt+F3` utilise toujours la visionneuse de Navigator. `Alt+F4` utilise le programme de `editors.ini` quand `F4`
utilise l'éditeur de Navigator, et inversement ; voir [l'éditeur](editor.md#ouvrir-un-fichier). Chaque fichier est
écrit avec des exemples au premier démarrage de Navigator. `highlight.ini` est décrit sous [Coloration
syntaxique](editor.md#coloration-syntaxique).
