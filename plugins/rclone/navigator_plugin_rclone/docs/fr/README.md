# rclone

Le plugin rclone ouvre dans un panneau n'importe quel stockage distant que connaît `rclone` (Google Drive, OneDrive, Dropbox, Box, pCloud, Mega, Backblaze B2, un serveur WebDAV et quelque soixante-dix autres) : vous pouvez les parcourir, afficher et modifier des fichiers, et les copier vers l'intérieur et vers l'extérieur avec `F5`. Il a besoin de la commande `rclone` ; sans elle, son entrée est grisée.

## Ouvrir un stockage distant

`Utilitaires > Connexion > Distant rclone...` (ou *Distant rclone* sous *Lien* dans la boîte `Alt+F1`/`Alt+F2`) ouvre un gestionnaire de connexions comme celui des autres protocoles (la page *Connexions* de l'Aide). Sous vos connexions enregistrées, il liste chaque stockage distant que `rclone config` a configuré, avec son type ; choisissez-en un et appuyez sur *Connecter*. `Ctrl+R` relit la liste.

- *Distant* est le nom du stockage distant, exactement tel que `rclone config` l'a nommé.
- *Répertoire* est l'endroit où le panneau commence ; vide, c'est la racine du stockage distant.
- *Configurer...* lance `rclone config` dans une fenêtre, pour configurer des stockages distants, les modifier ou les supprimer.

Une configuration rclone conservée chiffrée demande son mot de passe une fois, et celui-ci peut être conservé dans le trousseau du bureau.

Depuis la ligne de commande : `nav rclone://REMOTE/dir`.

## Ce qui fonctionne

Le listage, l'affichage, la modification, la copie vers l'intérieur et vers l'extérieur, la création de répertoires, le renommage et la suppression fonctionnent comme sur le disque, dans la mesure où le service le permet : sur un stockage distant qui ne sait pas renommer un répertoire, celui-ci est copié, puis l'original est supprimé.
