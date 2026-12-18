# Instantanés

Le plugin d'instantanés montre les versions antérieures d'un répertoire ou d'un fichier, à partir des instantanés que votre système de fichiers conserve déjà :

| Type | D'où ils viennent |
|---|---|
| snapper | Les instantanés Btrfs créés par snapper (openSUSE, Fedora et d'autres), avec leurs dates et leurs descriptions |
| Timeshift | Les instantanés de Timeshift, en mode Btrfs et en mode rsync (sur un autre disque aussi) |
| ZFS | Les instantanés d'un jeu de données (dataset) ZFS |
| `.snapshot` | Les instantanés qu'un NetApp ou un autre serveur de fichiers propose par NFS ou SMB |

Rien n'est modifié : les instantanés sont seulement lus, et récupérer quelque chose est une copie ordinaire.

## Versions précédentes

`Disque > Plugins > Versions précédentes...` liste les instantanés qui contiennent le répertoire du panneau actif, du plus récent au plus ancien, avec date, type, nom et description. Un instantané pris avant que le répertoire n'existe indique *(absent à ce moment)*. Choisissez-en un : le panneau actif va dans le répertoire tel qu'il était dans cet instantané, et l'autre panneau dans le répertoire tel qu'il est maintenant. Pour restaurer un fichier, copiez-le de l'autre côté avec `F5`.

Quand le panneau est déjà dans un instantané, la liste commence par *Version actuelle*, qui le ramène au répertoire tel qu'il est maintenant.

## Comparer à l'instantané

`Disque > Plugins > Comparer à l'instantané...` demande un instantané de la même façon, place les panneaux côte à côte et ouvre la fenêtre *Synchroniser* : chaque fichier qui diffère entre l'instantané et l'état actuel, sur toute la profondeur des deux arborescences. Son `F5` copie le côté choisi de l'autre côté, comme dans `Comparer les répertoires`.

## Versions d'un fichier

*Versions de ce fichier*, dans le menu contextuel d'un fichier (sous *Plugins*), liste la copie de ce fichier dans chaque instantané qui en contient une, de la plus récente à la plus ancienne. Leurs tailles et leurs dates montrent lesquelles diffèrent. `F3` en affiche une, `F5` la recopie et `..` revient au répertoire.

## Quand rien n'est trouvé

- Le répertoire est sur un système de fichiers sans instantanés (ext4, XFS sans instantanés LVM) : il n'y a rien à montrer.
- Les instantanés appartiennent à root. Sous openSUSE, `/.snapshots` n'est lisible que par root, et le plugin le dit au lieu de ne rien trouver. Lancez Navigator en tant que root, ou autorisez votre utilisateur à lire les instantanés, pour les voir.
- Les instantanés ZFS sont listés par nom sans qu'on regarde à l'intérieur, donc un instantané pris avant que le répertoire n'existe ne se révèle qu'à son ouverture.
