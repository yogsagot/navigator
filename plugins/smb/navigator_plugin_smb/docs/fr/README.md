# SMB (partage Windows)

Le plugin SMB ouvre dans un panneau les fichiers d'un partage Windows ou Samba : vous pouvez les parcourir, afficher et modifier des fichiers, et les copier vers l'intérieur et vers l'extérieur avec `F5`. Il a besoin du paquet Python `smbprotocol`, que l'installation du plugin apporte.

## Ouvrir un partage

`Utilitaires > Connexion > SMB (partage Windows)...` (ou *SMB* sous *Lien* dans la boîte `Alt+F1`/`Alt+F2`) ouvre un gestionnaire de connexions comme celui des autres protocoles (la page *Connexions* de l'Aide). Le premier nom de la ligne *Partage/rép.* est le partage, et ce qui le suit un répertoire à l'intérieur : `public/docs`. Si elle est laissée vide, le panneau liste les partages du serveur.

Un mot de passe est demandé quand le serveur en veut un, et peut être conservé dans le trousseau du bureau. Sans *Identifiant*, Navigator se connecte en invité, ou avec un ticket Kerberos que vous avez déjà.

Depuis la ligne de commande : `nav smb://user@server/share/dir`.

## Ce qui fonctionne

Le listage, l'affichage, la modification, la copie vers l'intérieur et vers l'extérieur, la création de répertoires, le renommage et la suppression fonctionnent comme sur le disque. Les permissions Windows ne sont ni affichées ni modifiées.
