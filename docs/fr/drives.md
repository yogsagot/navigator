# Ailleurs que sur le disque

Un panneau peut afficher autre chose que les répertoires de votre disque. Où qu'il soit, les fichiers s'affichent,
se modifient, se copient et se suppriment de la même façon.

## Archives

`Enter` sur une archive, comme un fichier zip ou tar, y entre comme s'il s'agissait d'un répertoire. Copiez-en des
fichiers, ou copiez-en dedans, avec `F5`. [Archives](archives.md) traite de la création et de l'extraction.

## Serveurs, conteneurs et appareils

*Utilitaires > Connexion* ouvre un panneau sur une autre machine ou un autre service. Chaque entrée garde la liste
des connexions que vous avez établies, pour vous reconnecter ; [Connexions](connections.md) décrit sa boîte.

| Entrée | Ce qu'elle atteint |
|---|---|
| *SSH (SFTP)*, `Alt+F11` | Un serveur par SSH |
| *FTP* | Un serveur FTP ou FTPS |
| *SMB* | Un partage Windows |
| *S3* | Un bucket dans S3 ou un service compatible |
| *Conteneur Docker*, *Conteneur Podman* | Les fichiers d'un conteneur en cours d'exécution |
| *Appareil Android* | Un téléphone ou une tablette, par `adb` |
| *Distant rclone* | Tout distant configuré dans `rclone`, comme Google Drive ou Dropbox |
| *Lien GVfs/KIO* | Tout ce que le bureau peut atteindre, comme un téléphone par MTP ou un serveur WebDAV |

Une entrée est grisée quand le programme dont elle a besoin n'est pas installé ; son infobulle nomme le programme.

Vous pouvez aussi taper une adresse là où un répertoire est demandé, comme `sftp://user@host/dir` ou
`smb://host/share`.

*Utilitaires > Shell distant* ouvre un shell sur le serveur, dans le conteneur ou sur l'appareil. *Utilitaires >
Déconnecter*, `Alt+H`, ferme une connexion ; un panneau qui l'affichait revient au disque.

## Volumes

*Disque > Volumes* liste les disques et les supports amovibles, et les monte, les démonte et les éjecte.

![La fenêtre Volumes : trois volumes avec leur type, leur taux de remplissage, leur espace libre et leur taille](shots/volumes.svg)

### Images disque

`Enter` sur une image disque, un fichier `.iso` ou `.img`, ou *Disque > Monter une image* avec le curseur dessus,
la monte en lecture seule et l'ouvre dans le panneau. *Disque > Démonter l'image*, dans l'image ou sur elle, la
démonte à nouveau et ramène les panneaux qui s'y trouvaient au fichier image. Cela nécessite udisks2, que la
plupart des bureaux font tourner ; *ENTER monte les images disque* sur la page [Panneaux](settings.md#panneaux-de-fichiers)
des réglages désactive le rôle de `Enter`.

## La Corbeille

![La Corbeille dans un panneau : un répertoire et quatre fichiers supprimés, et l'endroit d'où venait celui sous le curseur et la date de sa suppression](shots/trash.svg)

`F8` déplace les fichiers du disque vers la Corbeille au lieu de les supprimer quand *F8 met à la corbeille* est
coché sur la page [Panneaux](settings.md#panneaux-de-fichiers) des réglages. La boîte
[Suppression](file-operations.md#suppression) a alors *Mettre à la corbeille* coché ; décochez-le pour supprimer les
fichiers définitivement. [Annuler](file-operations.md#annulation), `Ctrl+Z`, reprend le dernier déplacement vers la
Corbeille.

*Disque > Corbeille*, ou un double clic sur la poubelle, affiche les fichiers de la Corbeille dans le panneau
actif. La ligne sous le panneau indique d'où venait le fichier sous le curseur et quand il a été supprimé.

- *Fichier > Restaurer depuis la corbeille* remet les fichiers sélectionnés là d'où ils venaient.
- `F8` à cet endroit les supprime définitivement.
- `F5` les copie ailleurs, comme depuis n'importe quel répertoire.

*Disque > Vider la corbeille* supprime définitivement tout le contenu de la Corbeille, après confirmation.

## Signets

`Alt+F1` et `Alt+F2` ouvrent une liste de répertoires en signet pour le panneau gauche et le panneau droit, et
`Alt+C` pour le panneau actif. [Signets](bookmarks.md) donne les touches de la liste.
