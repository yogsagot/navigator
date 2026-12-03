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

## Aperçu divisé

*Éditeur > Options > Aperçu divisé* (`Ctrl+Shift+P`, ou `‖` sur le cadre du bas) affiche un fichier Markdown ou HTML
rendu à droite de son texte, comme le montre la [vue balisage](viewer.md#ce-qui-est-affiché-à-part) de `F3`, et le tient
à jour à mesure que vous tapez. Le côté rendu suit le texte : son haut est la partie où se trouve la première ligne du
texte à l'écran. Faites glisser la ligne entre les deux pour élargir l'un ou l'autre côté ; un double clic les
partage de nouveau à parts égales. L'entrée est grisée pour les autres fichiers. Un fichier se rouvre avec la division
telle que vous l'aviez laissée.

![L'éditeur sur un fichier Markdown : le texte à gauche, les mêmes notes rendues à droite](shots/editor-preview.svg)

## Serveurs de langage

Un serveur de langage est un programme qui comprend un langage -- Python, C, Rust, Go, TypeScript et d'autres -- et
dit ce qui ne va pas dans un texte pendant qu'on l'écrit. Avec *Éditeur > Options > Serveur de langage* activé,
l'éditeur ouvre le texte sur le serveur correspondant à son type de fichier, lui envoie ce que vous tapez, et souligne
ce que le serveur signale. Avec *Numéros de ligne* activé, une marque à côté du numéro signale la ligne : une erreur,
un avertissement ou une remarque.

Le serveur connaît aussi les noms du texte : où chacun est défini, où il est utilisé, et ce qu'il est.

| Touche | Effet |
|---|---|
| `Alt+Down` | Aller au problème suivant, en revenant au premier après le dernier ; son message s'affiche au passage |
| `Alt+Up` | Aller au précédent |
| `F12` | Aller là où le nom sous le curseur est défini, en ouvrant son fichier s'il s'agit d'un autre -- dans un projet, dans un onglet de la fenêtre du projet ; plusieurs emplacements sont proposés dans une boîte |
| `Shift+F12` | Tous les endroits où le nom sous le curseur est utilisé, dans une boîte ; choisissez-en un pour y aller |
| `Ctrl+Alt+Left` | Revenir là d'où le dernier `F12` ou la dernière référence a été pris ; encore une fois pour le précédent |
| `Ctrl+Shift+I` | Ce que le serveur dit du nom sous le curseur -- son type, sa documentation -- à côté de lui, jusqu'à la touche suivante |
| `Ctrl+Space` | Les noms qui peuvent aller au curseur, dans une boîte en dessous ; taper réduit la liste, `Enter` met celui choisi à la place du nom commencé. S'il n'y en a qu'un, il est inséré aussitôt |
| `Ctrl+Shift+Space` | L'appel dans lequel se trouve le curseur : ses paramètres, celui en cours de saisie mis en évidence |
| `Ctrl+Alt+L` | Mettre le texte en forme comme le fait le serveur : retraits, espaces, sauts de ligne. Avec un bloc marqué, seulement ses lignes, si le serveur le peut |
| `Shift+F6` | Renommer le nom sous le curseur : il demande le nouveau nom, puis le change partout où il est utilisé |
| `Alt+Enter` | Ce que le serveur propose de faire ici -- corriger le problème sous le curseur, ranger les imports -- dans une boîte ; choisissez-en un pour le faire |

Ce que ces commandes changent est changé dans l'éditeur, jamais directement sur le disque : un fichier touché par le
changement qui n'est pas ouvert s'ouvre dans une fenêtre à lui, le texte modifié et non enregistré, pour que vous
puissiez le regarder et l'enregistrer -- ou l'y annuler, une étape par fichier. Une complétion qui nécessite un import
l'apporte aussi, dans la même étape d'annulation.

Une partie vient d'elle-même à mesure que vous tapez : après un `.`, la boîte des noms s'ouvre, et après une `(`, les
paramètres de l'appel s'affichent à côté du curseur et vous suivent de l'un à l'autre quand vous tapez les virgules
-- les caractères qui déclenchent cela sont le choix du serveur.

Toutes ces commandes se trouvent dans *Éditeur > Serveur de langage* et, d'un clic droit dans le texte, dans *Outils
du serveur de langage*, avec *Problèmes* (`Ctrl+Alt+P`), qui liste chaque problème dans une boîte où en choisir un.
Laisser la souris sur un mot souligné affiche aussi son message. `Ctrl+Shift+I` et `Ctrl+Shift+Space` n'atteignent
Navigator que dans un terminal qui parle le protocole clavier de kitty ; ailleurs, utilisez le menu.

L'option est désactivée pour un nouvel éditeur ; *Serveur de langage* dans *Options > Configuration >
Éditeur/Visionneuse* l'active pour tous. Le serveur lancé pour chaque fichier est défini par `lsp.ini`, à côté de
`navigator.ini`, qu'ouvre *Options > Fichier des serveurs de langage* :

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Chaque section est un [masque de fichiers](panels.md#masques-de-fichiers) ; la première qui correspond au fichier choisit le
  serveur.
- `command` est la ligne de commande du serveur. Vide, ou `none`, signifie aucun serveur pour ces fichiers.
- `language` est le nom du langage tel que les serveurs le connaissent.
- `roots` nomme les fichiers ou dossiers qui marquent le dossier racine d'un projet, cherchés à partir du dossier du
  fichier en remontant. Un serveur est lancé une fois par projet et partagé par tous ses fichiers, et arrêté une
  minute après la fermeture de son dernier fichier.

Le fichier liste les serveurs habituels : `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` et `jdtls`. Ils ne font pas partie de Navigator : installez ceux que
vous voulez. Un serveur non installé est signalé une fois, quand un fichier le demande pour la première fois. Seuls
les fichiers sur le disque sont ouverts sur un serveur ; un fichier sur un lecteur distant ou dans une archive est
modifié comme avant.

## Projets

![Un projet : l'arbre de son dossier à gauche, deux fichiers dans des onglets, et le texte du second](shots/project.svg)

*Fichier > Projets > Ouvrir* choisit un dossier dans un [arbre](trees.md#changer-de-répertoire) et l'ouvre comme projet :
une fenêtre d'éditeur avec les fichiers du dossier dans un arbre à gauche et un onglet par fichier ouvert au-dessus du
texte. Le dossier peut être sur le disque ou partout où un panneau peut aller, comme un serveur SFTP, une archive ou
un conteneur ; un fichier d'un autre lecteur est récupéré puis renvoyé quand vous l'enregistrez, comme le fait `F4`
à cet endroit.

| Touche ou souris | Effet |
|---|---|
| `Enter` ou un double clic sur un fichier de l'arbre | L'ouvrir dans un onglet, ou amener son onglet au premier plan |
| `Enter` sur un répertoire, `+`, `-` | Ouvrir ou fermer la branche |
| `Alt+F1` | Passer de l'arbre au texte et inversement |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | L'onglet suivant, le précédent |
| Un clic sur un onglet | Afficher son fichier |
| Un clic sur le `×` d'un onglet | Le fermer ; il demande d'abord si le texte a été modifié |
| Faire glisser un onglet | Le déplacer le long de la bande |
| Un clic droit sur un onglet | *Fermer*, *Tout fermer*, *Fermer les autres* |
| Faire glisser la ligne entre l'arbre et le texte | Élargir ou rétrécir l'arbre ; un double clic le remet en place |
| `Ctrl+R`, `Ctrl+H` dans l'arbre | Relire l'arbre ; afficher ou masquer les fichiers commençant par un point |

Chaque onglet garde son propre curseur, son bloc, ses repères et son historique d'annulation, et `F2`, la recherche
et le menu *Éditeur* agissent sur l'onglet affiché. `Ctrl+F2` enregistre chaque onglet modifié. Fermer la fenêtre
pose la question pour chaque fichier modifié tour à tour.

*Fichier > Projets > Liste* liste les projets ouverts auparavant, du plus récent au plus ancien, comme le fait la
liste des fichiers modifiés auparavant (`Space` en épingle un, `Delete` l'oublie). Un projet se rouvre tel que vous
l'avez laissé : ses onglets, celui affiché, la position dans chaque fichier, la largeur de l'arbre et ses branches
ouvertes. Les cinq derniers projets ouverts sont aussi listés à la fin du menu *Projets* lui-même, numérotés de `1` à
`5`.
