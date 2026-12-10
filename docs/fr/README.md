# Aide de Navigator

Navigator est une recréation du gestionnaire de fichiers à deux panneaux DOS Navigator pour les terminaux modernes.
Ces pages en sont le manuel : ce sont les mêmes fichiers que `F1` affiche dans Navigator.

## Premiers pas

L'écran comporte une barre de menus en haut, deux [panneaux](panels.md) de fichiers, une
[ligne de commande](console.md) en dessous, et sur la dernière ligne une barre des touches qui indique ce que font
les touches de fonction. Dans un terminal qui le signale, maintenir `Alt`, `Ctrl` ou `Shift` enfoncée montre ce
qu'elles font avec cette touche.

| Touche | Action |
|---|---|
| `Tab` | Passer d'un panneau à l'autre |
| `Enter` | Entrer dans un répertoire, ou ouvrir un fichier |
| `F3`, `F4` | [Afficher](viewer.md) ou [modifier](editor.md) le fichier |
| `F5`, `F6` | [Copier, ou renommer et déplacer](file-operations.md#copier-et-déplacer) |
| `F7` | Créer un répertoire |
| `F8` | Supprimer |
| `F10` | Ouvrir le menu |
| `Ctrl+O` | Afficher la [console](console.md) derrière les fenêtres |
| `Alt+X` | Quitter |
| `F1` | L'aide sur ce que vous faites ; voir [Aide sur l'aide](help.md) |

Chaque commande se trouve dans les menus, avec sa touche à côté. `Alt+Shift+P` trouve une commande d'après une
partie de son nom, que vous tapez.

![Le menu Fichier ouvert sous la barre de menus, chaque commande avec sa touche](shots/file-menu.svg)

## Sommaire

Fichiers et répertoires :

- [Panneaux](panels.md) : se déplacer, les vues, le tri, le marquage, le panneau d'informations, les colonnes, le
  filtre, la recherche de fichiers et de doublons, les fichiers liste
- [Opérations sur les fichiers](file-operations.md) : copier et déplacer, renommer, supprimer, annuler, les
  attributs, les liens, découper et combiner, UU, les sommes de contrôle, la conversion de texte,
  l'ouverture avec une autre application, l'impression
- [Archives](archives.md) : les formats, ouvrir, tester, créer une archive et en extraire
- [Comparer](compare.md) : des répertoires, la fenêtre de synchronisation, deux fichiers
- [Arborescences](trees.md) : l'arbre à côté d'un panneau, changer de répertoire, la fenêtre d'arborescence
- [Ailleurs que sur le disque](drives.md) : archives, serveurs, conteneurs, volumes, images disque, la Corbeille
- [Travailler en tant que root](as-root.md) : faire ce pour quoi vous n'avez pas les permissions, et l'accès root
- [Connexions](connections.md) : le gestionnaire de connexions, les mots de passe, les clés d'hôte, les
  redirections de port, les connexions enregistrées
- [Signets](bookmarks.md) : la liste et ses touches

Consulter les fichiers et les modifier :

- [La visionneuse](viewer.md) : ses touches, ouvrir un fichier, les pages, les PDF et les images, la recherche, le
  filtrage des lignes, l'arbre des données, les tables
- [L'éditeur](editor.md) : ses touches, ouvrir un fichier, les blocs, chercher et remplacer, aller à une ligne, les
  marges, la coloration syntaxique
- [Macros](macros.md) : les touches enregistrées, et les macros de l'éditeur

Travailler avec Navigator :

- [La ligne de commande et la console](console.md) : exécuter des commandes, les fenêtres de commande, les
  historiques
- [Démarrer Navigator](command-line.md) : les options de la commande `nav`
- [Fenêtres](windows.md) : passer d'une fenêtre à l'autre, deux vues d'un même texte, les opérations en
  arrière-plan, l'enregistrement du bureau, la liste des fenêtres, la palette de commandes
- [Boîtes de dialogue](dialogs.md) : leurs touches, et le choix d'un fichier
- [Copier et coller](clipboard.md) : les touches, les outils du presse-papiers, et ce que chaque terminal en fait
- [Réglages](settings.md) : chaque page de Options > Réglages
- [Touches et couleurs](customizing.md) : les raccourcis clavier, les couleurs d'un thème
- [Le menu utilisateur et les associations de fichiers](user-menu.md)
- [Extensions](plugins.md) : les activer, les désactiver, les installer et les supprimer, le catalogue, `nav plugin`

Outils :

- [La calculatrice](calculator.md) : ses quatre visages, les expressions et les touches
- [Utilitaires](utilities.md) : l'environnement, les
  informations système, le calendrier, la table des caractères, SmartPad, le menu système
- [Le jeu](game.md) : ses touches, le Top Ten, ses réglages

- [Aide sur l'aide](help.md) : l'aide là où vous êtes, et les touches de cette fenêtre
