# La ligne de commande et la console

Sous les panneaux se trouve une ligne de commande, et derrière les fenêtres une console : un terminal dans lequel
s'exécute votre shell.

## La ligne de commande

Tout ce que vous tapez pendant qu'un panneau a le clavier va dans la ligne de commande. `Enter` l'exécute dans le
shell, dans le répertoire du panneau actif, et la sortie apparaît dans la console.

![La ligne de commande avec « cat s » tapé et la liste des deux noms qui le complètent](shots/completion.svg)

| Touche | Effet |
|---|---|
| `Enter` | Exécuter la commande |
| `Ctrl+Enter` | Mettre sur la ligne le nom du fichier sous le curseur |
| `Ctrl+E`, `Ctrl+X` | Rappeler la commande précédente et la suivante |
| `Tab` | Compléter le mot en cours de saisie, quand la ligne contient du texte |
| `Esc` | Effacer la ligne |

Tant que la ligne contient du texte, `Left`, `Right`, `Home` et `End` la modifient. `Enter` sur un programme dans un
panneau l'exécute.

Après une commande, les panneaux relisent leurs répertoires, et le panneau actif suit le shell si la commande a
changé de répertoire.

## La console

`Ctrl+O` masque les fenêtres et affiche la console ; `Ctrl+O` à nouveau les fait revenir. Tant que les fenêtres sont
masquées, les touches vont au shell, ou au programme qui s'y exécute.

![La console : deux commandes tapées à l'invite du shell, ls -l et git status --short, avec leur sortie, et la ligne de commande en bas](shots/console.svg)

`Shift+PgUp` et `Shift+PgDn` font défiler en arrière ce que la console a affiché, et `Shift+Up` et `Shift+Down`
défilent d'une ligne.

Tant qu'un programme s'exécute dans la console, il reçoit toutes les touches, `F1` et `F10` compris ; quittez
d'abord le programme à sa propre manière.

## Une commande dans une fenêtre

Une commande peut s'exécuter dans une fenêtre à elle, à côté des panneaux, au lieu de la console. Commencez la ligne
de commande par `&`, ou appuyez sur `Shift+Enter` au lieu de `Enter`.

![Un shell distant dans une fenêtre intitulée ssh backup@files.example.org : le message d'accueil du serveur et une commande df avec sa sortie](shots/command-window.svg)

Le programme dans la fenêtre reçoit toutes les touches, sauf celles qui amènent une autre fenêtre au premier plan.
Quand il se termine, la fenêtre conserve sa sortie et son titre indique comment il s'est terminé ; `Esc` ou `Enter`
la ferme. Fermer la fenêtre pendant que le programme s'exécute met fin au programme.

*Utilitaires > Shell distant* ouvre un shell sur un serveur, dans un conteneur ou sur un appareil dans une telle
fenêtre.

## Exécuter une commande

*Fichier > Exécuter une commande système* demande une commande sur une ligne qui partage l'historique de la ligne de
commande.

- *Dans une fenêtre* l'exécute dans une fenêtre à elle, et non dans la console.
- *Agrandie* ouvre cette fenêtre sur tout le bureau.
- *Modale* garde le clavier dans cette fenêtre jusqu'à sa fermeture.

## Historique des commandes

`Alt+F8`, ou *Utilitaires > Historique des commandes*, liste les commandes que vous avez tapées, la plus récente en
dernier.

![La boîte Historique des commandes : six commandes, la première marquée comme conservée, et les boutons Exécuter, Insérer, Modifier, Tuer et Annuler](shots/command-history.svg)

- *Exécuter*, ou `Enter`, exécute la commande sous le curseur.
- *Insérer* la met sur la ligne de commande sans l'exécuter.
- *Modifier* la change dans une boîte ; la commande modifiée devient la plus récente.
- *Tuer*, ou `Del`, la retire de l'historique.

Ce que vous tapez sur la liste va dans la ligne *Filtre* au-dessus, et la liste n'affiche que les commandes qui
contiennent le texte, sans distinction de casse ; `Esc` l'efface, et le *X* à côté aussi.

*Utilitaires > Recherche floue dans l'historique*, `Alt+Shift+F8`, recherche avec `fzf` dans les commandes tapées
ici et dans le shell.

## Historiques de fichiers

`Alt+PgDn` liste les fichiers déjà visualisés et `Alt+PgUp` les fichiers déjà modifiés ; ce sont *Historique de
visualisation* et *Historique d'édition* dans le menu *Utilitaires*. *Ouvrir* ouvre à nouveau le fichier sous le
curseur, et *Supprimer* le retire de la liste.
