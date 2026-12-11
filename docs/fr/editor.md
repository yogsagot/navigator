# L'éditeur

`F4` ouvre dans l'éditeur le fichier sous le curseur. Chaque commande se trouve aussi dans le menu *Éditeur*, présent
dans la barre de menus tant qu'un éditeur est ouvert.

![L'éditeur sur un fichier Python : le texte en couleurs, et la ligne, la colonne, la fin de ligne et l'encodage sur le cadre du bas](shots/editor.svg)

## Touches

| Touche | Effet |
|---|---|
| `F2` | Enregistrer |
| `Shift+F2` | Enregistrer sous un autre nom |
| `Ctrl+F4` | Fermer l'éditeur ; il demande d'abord si le texte a été modifié |
| `Alt+Backspace` | Annuler |
| `Alt+Shift+Backspace` | Rétablir |
| `Ctrl+Y` | Supprimer la ligne |
| `Ctrl+Backspace` | Supprimer le mot à gauche |
| `Ctrl+N` | Insérer une ligne |
| `F7`, `Ctrl+F7` | [Rechercher et remplacer](#rechercher-et-remplacer) |
| `Alt+G` | [Aller à une ligne](#aller-à-une-ligne) |
| `Alt+PgUp` | Lister les fichiers modifiés auparavant |

## Ouvrir un fichier

| Touche ou entrée | Ce qu'elle ouvre |
|---|---|
| `F4` | Le fichier sous le curseur |
| `Alt+F4`, `Ctrl+K`, *Fichier > Modifier > Édition alternative* | Le fichier sous le curseur dans l'autre éditeur : voir plus bas |
| `Shift+F4`, *Fichier > Modifier > Nouveau fichier* | Un fichier que vous nommez dans une [boîte de fichiers](dialogs.md#choisir-un-fichier). Un nom qui n'existe pas encore est créé à l'enregistrement |
| *Fichier > Modifier > Ouvrir* | Un fichier choisi dans une boîte de fichiers, sans avoir besoin du gestionnaire de fichiers. Un nom qui n'existe pas encore est créé à l'enregistrement |
| `Alt+PgUp` | Un fichier de la liste des fichiers modifiés auparavant |

`F4` utilise l'éditeur de Navigator, et *Édition alternative* un autre programme : celui que `editors.ini` indique
pour le fichier ([associations de fichiers](user-menu.md#associations-de-fichiers)), sinon une liste des éditeurs installés
utilisables dans le terminal, comme `vim` ou `nano`, celui que vous choisissez tournant dans une fenêtre à lui. Avec
*Éditeur interne* décoché sur la page [Système](settings.md#système) des réglages, les deux touches échangent leurs
rôles : `F4` lance le programme de `editors.ini`, sinon `$EDITOR`, et *Édition alternative* utilise l'éditeur de
Navigator. `Ctrl+K` existe parce que beaucoup de gestionnaires de fenêtres ferment le terminal sur `Alt+F4`.

`F4` sur un répertoire ouvre ses [attributs de fichier](file-operations.md#attributs-des-fichiers).

Un fichier déjà modifié auparavant s'ouvre là où vous l'aviez laissé.

## Blocs et presse-papiers

Maintenez `Shift` en déplaçant le curseur, ou faites glisser la souris, pour marquer un bloc.

| Touche | Effet |
|---|---|
| `Ctrl+Ins`, `Ctrl+C` | Copier le bloc |
| `Shift+Del`, `Ctrl+X` | Couper le bloc |
| `Shift+Ins`, `Ctrl+V` | Coller |
| `Ctrl+Del` | Supprimer le bloc |
| `Alt+Shift+I`, `Alt+Shift+O` | Indenter et désindenter le bloc |
| `Alt+Shift+U`, `Alt+Shift+L` | Mettre le bloc en majuscules, en minuscules |
| `Alt+T` | Trier les lignes du bloc |
| `Alt+H` | Masquer ou afficher le bloc |

[Copier et coller](clipboard.md) explique quelles touches de copie et de collage fonctionnent dans quel terminal.

Le sous-menu *Options* modifie le comportement de cette fenêtre, comme l'indentation automatique, les numéros de ligne
et la coloration syntaxique. Ce avec quoi démarre un nouvel éditeur se règle sur la page
[Éditeur/Visionneuse](settings.md#éditeurvisionneuse) des réglages.

## Rechercher et remplacer

`F7` recherche du texte et `Ctrl+F7` le remplace. `Shift+F7` répète la dernière recherche, remplacement compris.

La boîte s'ouvre avec une supposition de ce que vous cherchez : le texte marqué s'il tient sur une ligne, sinon le mot
sous le curseur.

![La boîte Remplacer de l'éditeur : le texte cherché, le nouveau texte, les options, la direction, la portée et l'origine](shots/editor-replace.svg)

- *Texte cherché* est le texte à rechercher. `Down` sur la ligne ouvre l'historique des recherches précédentes.
- *Nouveau*, lors d'un remplacement, est ce qui prend sa place.

### Options

- *Respecter la casse* distingue les majuscules des minuscules.
- *Mots entiers* ignore une correspondance qui fait partie d'un mot plus long.
- *Demander confirmation* demande avant chaque remplacement : *Oui*, *Non*, *Tout* pour celui-ci et tous les
  suivants, ou *Annuler*.

### Où chercher

- *Direction* : *En avant* vers la fin du texte, ou *En arrière* vers son début.
- *Portée* : *Global* cherche dans tout le texte, *Texte sélectionné* seulement dans le bloc marqué.
- *Origine* : *Du début* commence au début de la portée, *Du curseur* au curseur.

### Remplacer

*OK* remplace la première correspondance. *Remplacer tout* les remplace toutes, et indique combien ont été
remplacées. Chaque remplacement peut être annulé séparément.

### La barre de recherche

`Ctrl+F` et `Ctrl+R` ouvrent une barre dans la fenêtre de l'éditeur au lieu d'une boîte. Elle cherche à mesure que
vous tapez, met en évidence chaque correspondance à l'écran, et peut chercher par expression régulière.

## Aller à une ligne

![La boîte Aller à la ligne avec 120, le dernier nombre tapé, dans sa ligne](shots/go-to-line.svg)

`Alt+G` demande un numéro de ligne et place le curseur sur cette ligne. Les lignes sont comptées à partir de 1. La
boîte s'ouvre avec le dernier nombre que vous avez tapé.

## Marges

![La boîte Marges de mise en forme : la marge gauche 0, la marge droite 72 et le retrait de paragraphe 4](shots/margins.svg)

*Éditeur > Paragraphe > Marges* règle les trois nombres entre lesquels travaille la mise en forme des paragraphes.
Ils ne valent que pour cette fenêtre d'éditeur ; les valeurs de départ viennent des réglages de l'éditeur.

- *Marge gauche* est la colonne où commence chaque ligne.
- *Marge droite* est la dernière colonne qu'une ligne peut atteindre.
- *Paragraphe* est la colonne où commence la première ligne d'un paragraphe.

Pour mettre en forme un paragraphe, marquez-le comme bloc et appuyez sur `Alt+J` pour le justifier, `Alt+L` pour
l'aligner sur la marge gauche, `Alt+R` sur la droite, ou `Alt+C` pour le centrer. Le bloc entier est traité comme un
seul paragraphe.

## Coloration syntaxique

L'éditeur et la visionneuse colorent le texte d'un programme, d'une page web, d'un fichier de configuration et de
bien d'autres selon la nature de chaque partie. La coloration qu'obtient un fichier est décidée par son nom, dans
`highlight.ini`, et pour un script sans extension connue par sa première ligne, comme `#!/bin/sh` :
*Options > Fichier de coloration* ouvre ce fichier dans l'éditeur.

```ini
[*.conf]
lexer = ini

[*.txt]
lexer = none
autowrap = on
right_margin = 72
```

- Chaque section est un [masque de fichiers](panels.md#masques-de-fichiers). La première section qui correspond au fichier et
  nomme un `lexer` choisit le langage ; un fichier qu'aucune section ne prend est laissé à Pygments, qui le devine.
- `lexer` nomme le langage, tel que Pygments le nomme (`python3 -m pygments -L lexers` les liste). `none` ne colore
  rien ; `auto` laisse Pygments deviner d'après le nom et le contenu.
- Une section peut aussi régler les options de l'éditeur pour ces fichiers, sous les noms qu'elles ont dans la
  section `[editor]` de `navigator.ini` : `auto_indent`, `insert_tabs`, `line_numbers`, `soft_wrap`, `autowrap`,
  `right_margin`, `line_ending` et d'autres. Chacune vient de la première section correspondante qui la règle. Les
  commentaires du fichier lui-même les listent toutes. Un fichier déjà modifié auparavant garde les options avec
  lesquelles il a été laissé.

Pour une seule fenêtre, *Éditeur > Type de fichier* (`Ctrl+Shift+H`) choisit un autre langage, et *Éditeur > Options >
Coloration syntaxique* active et désactive la coloration. Les couleurs sont celles du thème.
