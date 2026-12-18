# FTP

Le plugin FTP ouvre dans un panneau les fichiers d'un serveur FTP ou FTPS : vous pouvez les parcourir, afficher et modifier des fichiers, et les copier vers l'intérieur et vers l'extérieur avec `F5`. Il n'a besoin de rien d'installé : FTP fait partie de Python.

## Ouvrir un serveur

`Utilitaires > Connexion > FTP...` (ou *FTP* sous *Lien* dans la boîte `Alt+F1`/`Alt+F2`) ouvre un gestionnaire de connexions comme celui des autres protocoles (la page *Connexions* de l'Aide), avec une ligne de plus :

- *Chiffrer avec TLS (FTPS)* : cochée, la session et les données passent par TLS (`ftps://`) ; décochée, du FTP en clair
  (`ftp://`). Une nouvelle connexion commence décochée.

Un *Identifiant* laissé vide se connecte en anonyme. Un mot de passe est demandé quand le serveur en veut un, et peut être conservé dans le trousseau du bureau.

Depuis la ligne de commande : `nav ftp://user@host/dir`, ou `nav ftps://host/`.

## Ce qui fonctionne

Le listage, l'affichage, la modification, la copie vers l'intérieur et vers l'extérieur, la création de répertoires, le renommage, la suppression et la modification des permissions fonctionnent comme sur le disque. Un serveur qui liste ses fichiers avec `MLSD` donne leurs heures exactes ; le `LIST` d'un serveur plus ancien est lu du mieux possible. Une connexion que le serveur coupe est rétablie.
