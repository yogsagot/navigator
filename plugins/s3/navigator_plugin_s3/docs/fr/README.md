# Amazon S3

Le plugin S3 ouvre des buckets dans un panneau : sur Amazon S3, ou sur tout service qui parle son protocole, comme MinIO, Ceph, Cloudflare R2, Backblaze B2, Wasabi ou DigitalOcean Spaces. Vous pouvez les parcourir, afficher et modifier des fichiers, et copier des fichiers vers l'intérieur et vers l'extérieur avec `F5`. Il a besoin du paquet Python `boto3`, que l'installation du plugin apporte.

## Ouvrir un bucket

`Utilitaires > Connexion > S3 (Amazon S3)...` (ou *S3* sous *Lien* dans la boîte `Alt+F1`/`Alt+F2`) ouvre un gestionnaire de connexions comme celui des autres protocoles (la page *Connexions* de l'Aide), avec ces lignes :

| Ligne | Ce que c'est |
|---|---|
| *Point d'accès* | L'adresse du service. Une nouvelle connexion commence avec celle d'Amazon, `s3.amazonaws.com` ; une adresse régionale comme `s3.eu-west-1.amazonaws.com` fonctionne aussi. Toute autre adresse, comme `minio.lan:9000`, est un service à part entière |
| *Clé d'accès* | Qui vous êtes. Vide, elle utilise les identifiants AWS déjà configurés (l'environnement, `~/.aws`, le rôle d'une instance) ; le nom d'un profil de `~/.aws` utilise ce profil ; toute autre valeur est un ID de clé d'accès, et sa clé secrète est demandée comme un mot de passe |
| *Bucket/rép.* | Le bucket, et un répertoire à l'intérieur, où le panneau commence. Vide, ce sont les buckets qui sont listés |
| *Chiffrer avec TLS (HTTPS)* | Cochée, le service est joint en HTTPS (`s3://`) ; décochée, en HTTP en clair (`s3+http://`), comme l'est souvent un MinIO sur la machine voisine |

La clé secrète peut être conservée dans le trousseau du bureau quand elle est demandée ; elle n'est jamais écrite ailleurs.

Depuis la ligne de commande : `nav s3://s3.amazonaws.com/bucket/dir`, ou `nav s3+http://KEY@minio.lan:9000/bucket`.

## Ce qui est affiché

La racine liste les buckets du compte. Une clé qui n'a pas le droit de les lister peut tout de même ouvrir un bucket par son nom. Dans un bucket, les répertoires sont les préfixes des objets jusqu'à un `/`.

- Un fichier copié vers l'intérieur est envoyé en entier : un gros fichier part en plusieurs parties au fur et à mesure de sa lecture.
- Renommer un fichier le copie sur le serveur et supprime l'original. Un répertoire est copié, puis supprimé.
- Les objets n'ont ni permissions, ni propriétaires, ni liens à définir, et leur heure est celle de leur envoi.

## Quand cela échoue

Un point d'accès injoignable ferme la connexion, et le panneau revient au disque. Une clé secrète erronée est redemandée. Sans aucun identifiant, Navigator vous indique de fournir une clé d'accès ou d'en configurer une dans `~/.aws`.
