# Sauvegardes

Le plugin backups ouvre les dépôts [restic](https://restic.net) et [BorgBackup](https://www.borgbackup.org) dans un
panneau. Les instantanés d'un dépôt sont listés comme des répertoires, et chacun contient ce qu'il a sauvegardé. `F3`
affiche un fichier tel qu'il était alors, et `F5` copie des fichiers et des répertoires vers l'autre panneau : vous
pouvez restaurer uniquement ce dont vous avez besoin sans restaurer tout l'instantané. Rien dans un dépôt ne peut être
modifié d'ici.

Le plugin lance lui-même `restic` ou `borg` : celui que vous utilisez doit donc être installé. Quand une commande
manque, son entrée de menu est grisée et indique quoi installer.

## Ouvrir un dépôt

- `Utilitaires > Connexion > Dépôt restic...` ou `Dépôt borg...`, ou les mêmes entrées sous *Lien* dans la boîte
  `Alt+F1`/`Alt+F2`. Tapez le dépôt comme vous le donneriez à l'outil : un répertoire comme `/srv/backup`, ou un dépôt
  distant comme `sftp:ann@nas:/srv/restic`, `s3:s3.amazonaws.com/bucket` ou `ssh://ann@nas/./borg`.
- Sur le répertoire d'un dépôt dans un panneau, *Plugins > Ouvrir comme dépôt de sauvegarde* du menu contextuel (clic
  droit).

`Alt+H` (Déconnecter) le ferme, comme toute connexion.

## Ce qui est affiché

| Où | Quoi |
|---|---|
| La racine | restic : chaque instantané, nommé d'après le moment où il a été pris et son identifiant court (`2026-12-08_101500_ab12cd34`). borg : chaque archive sous son propre nom |
| Dans un instantané | Les fichiers et répertoires qu'il a sauvegardés, avec leurs tailles, dates et permissions ; les liens montrent vers où ils pointaient |

restic liste un répertoire à la fois, si bien que même un énorme instantané s'ouvre vite. borg ne peut lister une
archive qu'en entier : la première entrée dans une archive borg lit donc tous ses noms de fichiers (une seule fois : la
liste est conservée). Une grande archive peut prendre un moment.

`F3` récupère d'abord le fichier entier, car aucun des deux outils ne sait lire une partie d'un fichier.

## Mots de passe

Quand le dépôt est chiffré, Navigator demande son mot de passe (borg parle de phrase secrète), et *Enregistrer dans le
trousseau* le conserve dans le trousseau du bureau. Il parvient à l'outil par son environnement (`RESTIC_PASSWORD`,
`BORG_PASSPHRASE`), jamais par une ligne de commande que d'autres programmes pourraient voir.

Si votre environnement fournit déjà son mot de passe à l'outil (`RESTIC_PASSWORD_FILE`, `RESTIC_PASSWORD_COMMAND`,
`BORG_PASSCOMMAND` et autres), rien n'est demandé.

Le plugin lit les dépôts restic sans les verrouiller (`--no-lock`) : il peut donc les parcourir pendant qu'une
sauvegarde est en cours. Pour borg, c'est la ligne de commande 1.x qui est utilisée.
