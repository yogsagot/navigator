# Macros

Navigator a deux sortes de macros : les touches que vous enregistrez et rejouez n'importe où, et les macros écrites
dans un fichier pour l'éditeur.

## Macros de touches

Une macro de touches est un enregistrement de ce que vous tapez. Il y en a neuf, numérotées de 1 à 9, et elles sont
conservées d'une session à l'autre.

| Touche | Effet |
|---|---|
| `Ctrl+J` `R` `1` à `9` | Commencer l'enregistrement dans cette macro |
| `Ctrl+J` `R` et un chiffre quelconque, pendant l'enregistrement | Arrêter l'enregistrement |
| `Ctrl+J` `1` à `9` | Rejouer cette macro |

Appuyez sur les touches l'une après l'autre : `Ctrl+J`, puis `R`, puis le chiffre. Pendant l'enregistrement d'une
macro, `>MACRO<` s'affiche à côté de l'horloge.

Tout ce que vous tapez est enregistré, ainsi que ce que vous collez, dans n'importe quelle fenêtre ou boîte de
dialogue. L'enregistrement ne peut être ni commencé ni arrêté pendant qu'une boîte de dialogue est ouverte : ouvrez
donc la boîte après avoir commencé et fermez-la avant d'arrêter.

Pendant qu'un programme tourne dans la console ou dans une fenêtre de commande, `Ctrl+J` va au programme.

## Macros de l'éditeur

Une macro de l'éditeur est une liste nommée de commandes de l'éditeur. `Ctrl+J` `0` dans l'[éditeur](editor.md)
liste les macros du fichier en cours d'édition et rejoue celle que vous choisissez.

Les macros se trouvent dans `macros.ini`, qu'ouvre *Options > Configuration > Fichier de macros*. Une section nomme
les fichiers auxquels ses macros sont destinées, par des masques séparés par `;`. La section `[*]` vaut pour tous les
fichiers.

```ini
[*]
MACRO Date and time
  InsertDate
  PRINT ' '
  InsertTime
ENDMACRO

[*.c;*.h]
MACRO Block
  PRINT '{'^M'}'
  MoveUp
ENDMACRO
```

Chaque ligne d'une macro est l'une de celles-ci :

| Ligne | Effet |
|---|---|
| `PRINT 'text', n` | Tape le texte, `n` fois ; `n` peut être omis |
| `GOTOXY x, y` | Place le curseur à la colonne `x` de la ligne `y`, toutes deux comptées à partir de 0 |
| `GOTOX x`, `GOTOY y` | Va à la colonne seule, ou à la ligne seule |
| `MARK n`, `GOTO n` | Pose le repère `n`, de 1 à 9, ou y va |
| `Command, n` | Exécute une commande de l'éditeur, `n` fois |

Dans `PRINT`, le texte s'écrit entre apostrophes, et `''` à l'intérieur est une apostrophe. Hors des apostrophes,
`^M` est un caractère de contrôle, ici `Enter`, et `#13` un caractère donné par son code.

Une commande s'écrit sous le nom que lui donne DOS Navigator, comme `WordLeft`, `MoveUp` ou `DelChar`, ou sous son nom
dans `keybindings.ini`, comme `word_left`. Un nom inconnu est ignoré, et vous êtes informé duquel il s'agit.

Une ligne qui commence par `;` est un commentaire.
