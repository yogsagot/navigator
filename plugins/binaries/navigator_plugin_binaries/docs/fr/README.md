# Binaires

Le plugin binaries montre ce qu'est un exécutable ou une bibliothèque. `F3` sur l'un d'eux l'ouvre sous forme d'arbre,
comme `F3` affiche les données d'un fichier JSON : ouvrez une branche avec `Enter` ou `Right`, recherchez avec `F7`,
copiez une valeur avec `Ctrl+Shift+C`. `Shift+F3` passe aux octets du fichier, et `Alt+F3` affiche d'emblée les octets.

Un fichier est reconnu à ses premiers octets, non à son nom : un programme sans extension s'ouvre donc aussi :

| Type | D'où il vient |
|---|---|
| ELF | Linux, les BSD et la plupart des autres systèmes Unix : programmes, bibliothèques `.so`, objets `.o`, modules du noyau |
| PE | Windows et EFI : `.exe`, `.dll`, `.sys`, `.efi` |
| Mach-O | macOS et iOS, y compris les fichiers universels qui contiennent plusieurs architectures |

## Ce que contient l'arbre

- **Fichier** : le chemin, la taille et le type.
- **En-tête** : 32 ou 64 bits, l'ordre des octets, le processeur, le type (programme, bibliothèque, objet), le point
  d'entrée. Pour ELF, l'interpréteur du programme (l'éditeur de liens dynamique).
- **En-têtes de programme**, **Sections** (ELF, PE), **Commandes de chargement** et **Segments** (Mach-O) : où se trouve
  chaque partie dans le fichier et en mémoire.
- **Dynamique** (ELF) : les bibliothèques dont il a besoin, son propre soname et ses chemins d'exécution.
- **Bibliothèques requises** : chaque bibliothèque qu'il charge, et où elle serait trouvée sur cet ordinateur, ou
  *introuvable*. Pour ELF, c'est ce que ferait l'éditeur de liens dynamique : les chemins d'exécution,
  `LD_LIBRARY_PATH`, `/etc/ld.so.cache` et les répertoires par défaut, en ne retenant qu'une bibliothèque du même
  processeur et de la même taille. **Toutes les bibliothèques chargées** suit aussi les besoins des bibliothèques
  elles-mêmes, comme le fait `ldd`, sans rien exécuter. Pour un fichier Windows, seul son propre répertoire est examiné.
- **Symboles**, **Symboles dynamiques** (ELF, Mach-O), **Importations** et **Exportations** (PE) : chaque nom, son type
  et son adresse, ou *non défini* quand une autre bibliothèque le fournit.
- **Chaînes** : les suites de texte lisible du fichier, telles que `strings` les trouve, chacune sous son décalage.
- **Problèmes** : ce qui n'a pas pu être lu, quand le fichier est endommagé ou tronqué. Ce qui a pu être lu reste
  affiché.

Un gros fichier est lu sous une boîte *Lecture du fichier*, que `Esc` annule. Seuls les fichiers sur le disque sont lus
ainsi ; sur un autre lecteur, `F3` affiche les octets.

Le menu contextuel (clic droit) d'un panneau propose, sous *Plugins*, *Informations binaires* sur un fichier exécutable
ou une bibliothèque, qui ouvre l'arbre même quand `F3` est réglé pour afficher les octets.

## Réglages

`Options > Réglages > Binaires` :

| Réglage | Ce qu'il fait |
|---|---|
| *F3 ouvre les informations d'un exécutable* | Désactivé, `F3` affiche les octets d'un binaire comme pour tout fichier ; le menu contextuel (sous *Plugins*) ouvre toujours l'arbre |
| *Chaîne la plus courte* | Le nombre minimal de caractères consécutifs compté comme une chaîne (6 par défaut) |
| *Nombre maximal de chaînes* | Le plus grand nombre de chaînes que contient l'arbre (50000 par défaut) ; 0 n'en liste aucune et lit plus vite |
