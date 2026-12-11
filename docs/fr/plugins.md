# Extensions

Une extension est du code écrit par quelqu'un d'autre que les auteurs de Navigator, que Navigator charge à son
démarrage. Une extension peut ajouter des commandes, des entrées de menu, des fenêtres, des réglages, des colonnes de
panneau, des connexions et des formats d'archive, ou refuser une opération (une extension peut par exemple empêcher
la suppression de certains fichiers). Les extensions ne font pas partie de DOS Navigator, qui n'en avait aucune.

**Une extension s'exécute avec vos droits** : elle peut lire et modifier tout ce que vous pouvez lire et modifier.
Installez les extensions depuis le catalogue, dont quelqu'un a lu les extensions, ou auprès de personnes de confiance.

Toute modification des extensions prend effet au prochain démarrage de Navigator. Navigator ne charge ni ne décharge
jamais une extension pendant qu'il tourne.

## Où les extensions s'ajoutent aux menus

Les extensions n'allongent pas les menus de Navigator. Un jeu se trouve dans `≡ > Jeux`, qui prend la place de *Jeu*
dès qu'une extension de jeu est installée, avec le jeu de Navigator en premier. Ce qu'une extension ajoute à un autre
menu se trouve dans le sous-menu *Plugins* de ce menu (`Utilitaires > Plugins`, `Disque > Plugins`), de même que ce
qu'elle ajoute à un menu du clic droit se trouve dans le sous-menu *Plugins* de ce menu. Chacun n'apparaît que
lorsqu'une extension y a mis quelque chose.

Une fonction qui faisait partie de Navigator avant de devenir l'une des [extensions de Navigator](#les-extensions-de-navigator) garde son
ancienne place : *Fichier > Projets*, *Fichier > Encodage > Chiffrement*, *Éditeur > Options > Aperçu divisé*, *Éditeur > Commandes du serveur de langage*, *Disque > Tailles des répertoires*, et les
entrées de *Utilitaires > Connexion* et de *Utilitaires > Shell distant*.

## Les extensions de Navigator

Les auteurs de Navigator écrivent aussi ces extensions, mais elles ne font pas partie des paquets de Navigator :
installez-en une depuis [le catalogue](#le-catalogue) ou avec `nav plugin install ID`. Une fois installée, son manuel
figure sous *Plugins* à la fin du sommaire de l'aide.

| Extension | Ce qu'elle ajoute |
|---|---|
| `ftp`, `smb`, `s3`, `rclone` | Les serveurs FTP et FTPS, les partages Windows et Samba, Amazon S3 et les stockages compatibles, et tous les remotes de rclone |
| `containers`, `k8s` | Les conteneurs Docker et Podman, les appareils Android via adb, les pods Kubernetes |
| `documents` | reStructuredText, PDF, EPUB, Word, OpenDocument et d'autres, affichés comme une page par `F3` |
| `encryption` | *Fichier > Encodage > Chiffrement*, avec GnuPG ou age |
| `dirsizes` | *Disque > Tailles des répertoires* : ce qui occupe la place sous un répertoire |
| `preview` | *Éditeur > Options > Aperçu divisé*: Afficher un texte Markdown ou HTML mis en forme à côté de lui-même |
| `lsp` | *Éditeur > Commandes du serveur de langage*: Ouvrir le texte sur le serveur de langage que lsp.ini lui attribue |
| `api` | *Utilitaires > Plugins > Client API* : des requêtes HTTP envoyées et conservées à la manière de Bruno, avec environnements et historique ; import de Postman, OpenAPI et cURL |
| `irc` | *Utilitaires > Plugins > Client IRC* : IRC à la manière de mIRC, un onglet par canal et par discussion privée, avec journaux et transferts de fichiers DCC |
| `projects` | *Fichier > Projets* : l'arborescence d'un dossier à côté de l'éditeur, ses fichiers dans des onglets |
| `processes`, `services` | La liste des processus et le moniteur système ; les services du système |
| `git`, `vcs` | Le journal, les commits et les branches de git ; les lettres d'état pour git, Mercurial, Subversion et Jujutsu |

Le catalogue liste les autres : sauvegardes, instantanés, coffres, étiquettes, photos, musique, outils PDF, un lecteur
de musique, tâches cron, un partage web, un assistant et des jeux.

## La boîte Plugins

`Options > Plugins` liste chaque extension, avec sa version et son état :

| État | Ce qu'il signifie |
|---|---|
| En cours | Chargée et en fonctionnement |
| Désactivé | Désactivée ; Navigator ne la charge pas |
| Échec | Elle a levé une erreur pendant son chargement ou son démarrage, et a été laissée de côté. Les lignes sous la liste disent d'abord pourquoi ; [`Pourquoi`](#quand-une-extension-échoue) affiche le rapport complet |
| Pour un autre Navigator | Elle a été écrite pour une autre version de Navigator, ou de son interface d'extensions, et n'est pas chargée |
| Actif au redémarrage, Inactif au redémarrage, Supprimé au redémarrage, *version* au redémarrage | Un changement qui attend que Navigator redémarre |

Les lignes sous la liste concernent l'extension sous le curseur : pourquoi elle a échoué ou est laissée de côté, le
cas échéant, puis sa description, sa catégorie et ses étiquettes, puis sa provenance : installée par Navigator,
installée avec pip, ou un répertoire dans `plugins/` à côté de `navigator.ini`.

| Bouton | Ce qu'il fait |
|---|---|
| Activer, Désactiver | Active ou désactive l'extension à partir du prochain démarrage. C'est écrit dans `navigator.ini`, sous `[plugins]` |
| Supprimer | Supprime une extension installée par Navigator, et demande s'il faut aussi supprimer ses réglages, ses tables dans la base de données et ses fichiers. Une extension installée avec pip se supprime avec pip ; une extension dans `plugins/`, en supprimant son répertoire |
| Installer | Installe une extension depuis un fichier ou une adresse (voir plus bas) |
| Catalogue | Ouvre [le catalogue](#le-catalogue) |
| Réglages | Ouvre la page de l'extension dans `Options > Réglages`, pour une extension en cours qui en a une |
| Pourquoi | Pour une extension qui a échoué ou est laissée de côté : [pourquoi](#quand-une-extension-échoue), en entier |
| Redémarrer | Redémarre Navigator en gardant les fenêtres sur le bureau, pour que les changements prennent effet. Il pose les mêmes questions que pour quitter sur les textes non enregistrés et le travail en arrière-plan |
| Fermer | Ferme la boîte. Ce qu'ont fait les boutons est conservé |

## Quand une extension échoue

`Pourquoi` ouvre une boîte indiquant la raison de l'échec de l'extension et, en dessous, le rapport que Navigator a
écrit dans `errors.log` (à côté de sa base de données) quand l'extension a levé une erreur pendant son import, son
enregistrement ou son démarrage : l'erreur et les lignes de code d'où elle vient, la dernière ligne étant l'erreur
elle-même. `Copier` met la raison et le rapport dans le presse-papiers, pour les envoyer à la personne qui maintient
l'extension. Une extension laissée de côté avant qu'aucun de son code n'ait tourné (son `plugin.toml` n'a pas pu être
lu, ou elle est faite pour un autre Navigator) n'a pas de rapport : la raison est tout ce qu'il y a.

Raisons fréquentes :

| Raison | Que faire |
|---|---|
| `loading: ModuleNotFoundError: No module named ...` | L'extension a besoin d'une bibliothèque qui n'est pas installée. Réinstallez-la depuis le catalogue, qui installe ce dont elle a besoin, ou installez la bibliothèque |
| `... is not an installed package` | Un point d'entrée nomme un paquet que Python ne trouve pas : une extension supprimée avec pip, mais pas entièrement. Réinstallez-la ou supprimez-la avec pip |
| `... has the id` | Deux extensions ont le même identifiant ; la première trouvée est chargée et l'autre laissée de côté |

## Le catalogue

`Catalogue` lit l'index des extensions, la liste des extensions que les mainteneurs de Navigator ont lues, et les
affiche dans une grille aussi grande que l'écran le permet. Tapez dans `Rechercher` (ou tapez simplement dans la
grille) pour garder les extensions qui ont chaque mot tapé dans leur nom, leur description ou leurs étiquettes.
`Catégorie` garde celles d'un genre : fichiers et lecteurs, visionneuses et documents, développement, système,
multimédia, productivité, IA, jeux, ou toutes. Chaque ligne affiche :

| Colonne | Ce qu'elle affiche |
|---|---|
| État | *Installée*, *Mise à jour* (une version plus récente que la vôtre est sortie), *Indisponible* (aucune version ne convient à ce Navigator, à ce Python ou à cet ordinateur), ou rien : pas installée |
| Extension, Nom | L'identifiant de l'extension et son nom |
| Catégorie | Le genre d'extension (sur un écran assez large ; sinon, il est affiché sous la grille) |
| Dernière | Sa version la plus récente qui convient à ce Navigator, à ce Python et à cet ordinateur |
| Installée | La version que vous avez, s'il y en a une |
| Description | Ce qu'elle fait (sur un écran assez large ; sinon, c'est affiché sous la grille) |

Les extensions installées sont dessinées dans la couleur de surbrillance de la liste, les mises à jour en gras et les
indisponibles en pâle. Cliquez sur le titre d'une colonne pour trier selon elle, et encore une fois pour inverser. La
ligne au-dessus de la grille compte les extensions listées, combien sont installées et combien ont une mise à jour.
Sous la grille figurent la description de l'extension sous le curseur, sa catégorie et ses étiquettes, et ce qui en
est installé.

Le bouton à côté dit ce qu'il fera : `Installer` installe la version convenable la plus récente, `Mettre à jour`
remplace votre version par celle-ci, et il affiche `Installée` (et ne fait rien) quand vous avez la dernière. Un
double-clic sur une ligne, ou Entrée dessus, fait de même. Le catalogue reste ouvert, sa ligne devenant *Installée*,
pour que vous puissiez passer à l'extension suivante. `Tout mettre à jour`, en haut, met à jour chaque extension qui a
une mise à jour, l'une après l'autre sous une barre de progression ; `Annuler` s'arrête une fois terminée
l'installation en cours, et une extension qui échoue est signalée à la fin tandis que les autres sont quand même mises
à jour. Ce qui est installé tourne à partir du prochain démarrage de Navigator : fermer le catalogue ramène à la boîte
Plugins, où `Redémarrer` s'en charge.

Chaque extension et chaque bibliothèque dont elle a besoin est téléchargée et vérifiée par rapport à la somme de
contrôle que donne l'index ; un fichier qui diffère est refusé. L'index est signé, et Navigator vérifie la signature
quand `gpg` est installé. Quand la ligne en bas du catalogue dit que l'index n'est pas vérifié, Navigator n'a pas pu
le vérifier, et s'en remet à la connexion sécurisée et aux sommes de contrôle.

## Installer depuis un fichier

`Installer` demande le wheel d'une extension (un fichier `.whl`), un `.zip` de son paquet, ou une adresse `https://`
de l'un ou de l'autre. Personne n'a examiné une extension installée ainsi, aussi Navigator demande-t-il confirmation
avant de l'installer.

## Depuis la ligne de commande

La commande `nav plugin` fait la même chose sans ouvrir Navigator :

```
nav plugin list                    chaque extension et son état
nav plugin search WORDS            les extensions du catalogue avec ces mots (--category ID : d'un genre)
nav plugin install NAME            une extension du catalogue (NAME==VERSION pour une version précise)
nav plugin install FILE.whl        une extension depuis un fichier ou une adresse https://, après confirmation
nav plugin update                  les versions plus récentes de ce que le catalogue a installé
nav plugin disable NAME            et enable
nav plugin remove NAME             --purge supprime aussi ses réglages, ses tables et ses fichiers
nav plugin info NAME               ce que l'extension dit d'elle-même, et où elle se trouve
```

`nav --no-plugins` démarre Navigator sans aucune extension, ce qui aide quand une extension empêche Navigator de
fonctionner.

## Où sont gardées les extensions

Navigator garde les extensions qu'il installe dans `~/.local/share/navigator/plugins/` (sous `$XDG_DATA_HOME` quand
il est défini), et les fichiers propres à une extension dans `~/.local/share/navigator/plugin-data/`. Navigator ne
charge aucune extension depuis un répertoire qu'un autre utilisateur peut modifier. Les pages d'aide d'une extension
figurent sur la page du sommaire de cette aide, sous *Plugins*.
