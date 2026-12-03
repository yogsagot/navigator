# Archives

Navigator présente une archive comme un répertoire : `Enter` sur un fichier zip ou tar y entre, et ses fichiers
peuvent être visualisés et copiés vers l'extérieur comme n'importe quels autres. Cette page explique comment ouvrir,
créer et décompresser des archives.

## Ouvrir une archive

![Un fichier zip ouvert dans un panneau en vue détaillée : ses répertoires et fichiers avec leur taille, leur taille compressée, leur taux et leur date, et la taille compressée et le taux du fichier sous le curseur](shots/open-archive.svg)

`Enter` ou `Ctrl+PgDn` sur une archive y entre ; `..` à sa racine en ressort. `Enter` reconnaît une archive à son
nom : `.zip`, `.tar.gz`, `.7z`, `.deb` et autres. *Fichier > Archive > Ouvrir l'archive*, ou `Ctrl+PgDn`, ouvre le
fichier sous le curseur comme une archive quel que soit son nom ; c'est ainsi que l'on regarde à l'intérieur d'une
bibliothèque statique (`.a`) ou d'une AppImage, que `Enter` exécuterait. Lorsque *ENTER ouvre les archives* est
décoché à la page [Panneaux](settings.md#panneaux-de-fichiers) des réglages, seul `Ctrl+PgDn` le fait.

À l'intérieur, `F5` copie les fichiers vers l'extérieur. Lorsque le format peut être modifié, `F8` supprime des
fichiers et l'on peut aussi y copier des fichiers. La vue détaillée affiche la taille compressée de chaque fichier
et son taux de compression.

| Format | Ce qu'il faut | Modifiable |
|---|---|---|
| ZIP, TAR, et TAR compressé avec gzip, bzip2 ou xz | Rien | Oui |
| Un fichier unique compressé avec gzip, bzip2, xz ou lzma | Rien | Seulement ce fichier |
| TAR ou un fichier unique compressé avec zstd | Le programme `zstd`, avant Python 3.14 | Oui ; pour un fichier unique, seulement ce fichier |
| 7Z | 7-Zip (`7z`, `7zz` ou `7za`) | Oui |
| RAR | `unrar`, ou `7z` ou `7zz` de 7-Zip | Seulement avec `rar` de RARLAB |
| Paquets Debian et RPM, CPIO, bibliothèques statiques (`.a`) | Rien | Non |
| Images SquashFS et AppImages | `unsquashfs`, de squashfs-tools | Non |

Lorsqu'un programme manque, `Enter` indique lequel installer au lieu d'exécuter le fichier. Une archive protégée par
un mot de passe le demande.

## Tester une archive

*Fichier > Archive > Tester l'archive*, à l'intérieur d'une archive, lit entièrement les fichiers sélectionnés et
vérifie chacun d'eux, ou l'archive entière lorsque le curseur est sur `..` et que rien n'est marqué. Un fichier qui
échoue à la vérification est nommé. *Tester seulement* dans la boîte [Extraire des fichiers](#extraire-des-fichiers) fait
la même chose depuis l'extérieur.

## Créer une archive

`Shift+F1`, ou *Fichier > Archive > Créer une archive*, compresse la sélection dans une nouvelle archive.

![La boîte Créer une archive : le nom de l'archive, son type, la compression et trois options](shots/create-archive.svg)

- *Archiver dans* est le nom de l'archive. La ligne s'ouvre sur le répertoire de l'autre panneau ; un nom sans
  répertoire crée l'archive dans le répertoire courant. *Arbore* choisit le répertoire dans une arborescence. Si
  l'archive existe déjà, on vous demande s'il faut y ajouter les fichiers ou la remplacer.
- *Type d'archive* choisit le format. L'extension du nom suit le type, et taper une extension choisit le type. Un
  type qui nécessite un programme que vous n'avez pas installé est grisé, et la ligne au-dessus des boutons indique
  lequel.
- *Compression* arbitre entre le temps et la taille, de *Aucune* à *Ultra*. Les niveaux qu'un format n'a pas sont
  grisés ; un TAR simple n'en a aucun.
- *Mot de passe* chiffre l'archive. Il est disponible pour ZIP et 7Z lorsque 7-Zip est installé, et pour RAR. On
  vous demande de le taper une seconde fois.

Options :

- *Garder les chemins* conserve dans l'archive les répertoires de chaque fichier, et pas seulement son nom.
- *Déplacer fichiers* supprime les fichiers une fois qu'ils sont dans l'archive.
- *Suivre les liens* compresse ce vers quoi pointe un lien, et non le lien lui-même.

## Extraire des fichiers

![La boîte Extraire des fichiers : où extraire, Extraire avec les chemins coché, Tester seulement, et les boutons OK, Annuler, Arbore et Aide](shots/extract.svg)

`Shift+F2` sur une archive, ou *Fichier > Archive > Extraire l'archive*, la décompresse dans le répertoire que vous
indiquez. À l'intérieur d'une archive, *Extraire vers* décompresse la sélection.

- *Extraire avec les chemins* crée les répertoires de l'archive. Sans cette option, chaque fichier va directement
  dans le répertoire cible.
- *Tester seulement* vérifie que l'archive ne contient pas d'erreurs et n'écrit rien.

*Arbore* choisit le répertoire cible dans une arborescence.
