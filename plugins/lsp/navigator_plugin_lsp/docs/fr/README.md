# Serveurs de langage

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
| `F12` | Aller là où le nom sous le curseur est défini, en ouvrant son fichier s'il s'agit d'un autre -- dans un projet (extension *projects*), dans un onglet de la fenêtre du projet ; plusieurs emplacements sont proposés dans une boîte |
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

L'option est désactivée pour un nouvel éditeur ; *Serveur de langage* dans *Options > Réglages > Serveur de langage* l'active pour tous. Le serveur lancé pour chaque fichier est défini par `lsp.ini`, à côté de
`navigator.ini`, qu'ouvre *Options > Fichier des serveurs de langage* :

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Chaque section est un [masque de fichiers](../panels.md#masques-de-fichiers) ; la première qui correspond au fichier choisit le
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
