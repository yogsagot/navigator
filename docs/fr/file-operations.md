# Opérations sur les fichiers

La copie, le déplacement, la création de liens, le découpage et l'encodage portent sur la sélection : les fichiers
marqués du panneau actif, ou le fichier sous le curseur lorsque rien n'est marqué. La plupart d'entre eux proposent
le répertoire de l'autre panneau comme destination du résultat.

## Copier et déplacer

`F5` copie la sélection et `F6` la renomme ou la déplace. Les deux ouvrent la même boîte : une ligne indiquant la
destination, les modes de copie et quatre options.

![La boîte Copier : où copier, que faire des fichiers déjà présents, et quatre options](shots/copy.svg)

### Destination

Ce que vous tapez dans la ligne détermine ce qui se passe :

| Vous tapez | Ce que cela signifie |
|---|---|
| Un répertoire qui existe, ou un nom se terminant par `/` | Les fichiers vont dans ce répertoire |
| Un nom avec `*` ou `?` | Chaque fichier est renommé selon ce masque, à sa destination |
| Tout autre nom, avec un seul fichier sélectionné | Le nouveau nom du fichier |
| Tout autre nom, avec plusieurs fichiers sélectionnés | Un répertoire à créer pour y copier les fichiers |

Un masque s'applique séparément au nom et à l'extension : `*.bak` donne à chaque fichier l'extension `bak`. Un
masque sans point couvre le nom entier, donc `*` garde chaque nom tel quel.

`F10`, ou le bouton *Arbore*, choisit le répertoire dans une arborescence. `Down` sur la ligne ouvre l'historique
des endroits où vous avez copié auparavant.

### Que faire des fichiers déjà présents

| Mode | Ce qu'il fait |
|---|---|
| *Remplacer tous les fichiers existants* | Les remplace sans demander |
| *Ajouter à tous les fichiers existants* | Ajoute chaque fichier à la fin de celui déjà présent |
| *Demander avant de remplacer* | Demande pour chacun. La réponse peut valoir pour tous les suivants |
| *Ignorer tous les fichiers existants* | Les laisse tels quels et copie les autres |
| *Mettre à jour les vieux fichiers* | Ne remplace un fichier que lorsque celui qui est copié est plus récent |

Lorsque la question est posée, *Renommer* vous permet de donner plutôt un autre nom à la copie.

### Options

- *Vérifier l'espace libre* s'arrête avant de copier lorsque la destination n'a pas assez de place.
- *Conserver les attributs* garde les permissions, le propriétaire et les dates sur les copies. Ce qui n'a pas pu
  être conservé est signalé ; la copie elle-même réussit quand même.
- *Suivre les liens* copie ce vers quoi pointe un lien, et non le lien lui-même.
- *Supprimer les sources* supprime les originaux une fois copiés, ce qui fait de la copie un déplacement.

Le mode et les options sont mémorisés jusqu'à ce que vous quittiez Navigator.

### Pendant l'opération

La boîte de progression affiche la vitesse et le temps restant. *Arrière-plan* envoie la copie à l'arrière-plan
pour que vous puissiez continuer à travailler : un pourcentage apparaît dans la barre de menus, et un clic dessus
fait revenir la boîte. Si la copie a une question pendant qu'elle est en arrière-plan, le pourcentage affiche un
`?` et vous attend. *Arrêter* demande confirmation avant d'abandonner la copie.

Les fichiers copiés perdent leur marque ; les fichiers ignorés la gardent.

`Ctrl+Z` annule la copie ; voir [Annulation](#annulation).

## Créer un répertoire

`F7` crée un répertoire dans le panneau actif. Tapez un chemin tel que `a/b/c` pour créer chaque répertoire du
chemin, ou plusieurs noms séparés par `;` pour en créer plusieurs.

![La boîte Créer un répertoire, avec une ligne pour le nom](shots/make-directory.svg)

## Renommage rapide

`Shift+F6`, ou *Fichier > Outils de renommage > Renommage rapide*, demande dans une petite boîte le nouveau nom du
fichier sous le curseur. Il renomme un seul fichier sur place ; pour déplacer un fichier, ou pour en renommer
plusieurs selon un masque, utilisez `F6`.

## Renommage multiple

`Alt+A`, ou *Fichier > Outils de renommage > Renommage multiple*, renomme les fichiers marqués selon un même
modèle. La liste de la moitié inférieure affiche chaque nouveau nom avant que quoi que ce soit ne soit fait, et la
ligne en dessous indique ce qui ne va pas lorsqu'un nom ne peut pas être utilisé : un nom vide, un nom contenant
`/`, deux fichiers recevant le même nom, ou un nom déjà pris.

![La boîte Renommage multiple : les masques, la recherche et le remplacement, les options, le compteur, et la liste des anciens et nouveaux noms](shots/multi-rename.svg)

Un nouveau nom est construit en trois étapes.

**Les masques.** *Masque du nom* construit le nom et *Masque d'extension* l'extension. Le texte est pris tel quel,
et un paramètre entre crochets est remplacé :

| Paramètre | Représente |
|---|---|
| `[N]` | L'ancien nom sans son extension |
| `[N3]` | Son troisième caractère |
| `[N2-5]` | Ses caractères du deuxième au cinquième |
| `[N2-]` | À partir du deuxième caractère |
| `[N2,4]` | Quatre caractères à partir du deuxième |
| `[N-3-]` | Les trois derniers caractères |
| `[E]` | L'ancienne extension, découpée de la même manière |
| `[P]` | Le nom du répertoire contenant le fichier, découpé de la même manière |
| `[C]` | Un compteur, d'après *Compteur*, *Pas* et *Chiffres* |
| `[C10+5:3]` | Un compteur qui commence à 10, avance de 5 et a trois chiffres : 010, 015, 020 |
| `[Y]` `[M]` `[D]` `[h]` `[m]` `[s]` | La date et l'heure de modification du fichier |
| `[[]` `[]]` | Un `[` et un `]` |

Un masque d'extension vide laisse le nom sans point.

**Rechercher et remplacer.** *Rechercher* et *Remplacer par* agissent sur le nom entier construit par les masques.

- *Expression régulière* traite la recherche comme une expression régulière ; le remplacement peut alors utiliser
  `\1` pour un groupe.
- *Respecter la casse* distingue les majuscules des minuscules.
- *1re occurrence seule* remplace une seule occurrence dans chaque nom, et non toutes.

**Casse.** *Inchangée*, *minuscules*, *MAJUSCULES*, *Initiales Des Mots* ou *Première lettre*.

*Nettoyer les noms* répare les noms avant les trois étapes : les octets qui ne sont pas de l'UTF-8 sont lus dans la
*Page de code* que vous choisissez, les caractères de contrôle deviennent `_`, et les noms d'un même répertoire qui
ne diffèrent que par la casse sont numérotés.

Un fichier dont le nom ressort identique n'est pas touché. Les noms qui s'échangent entre fichiers, `a` en `b` et
`b` en `a`, sont renommés correctement.

### Noms à nettoyer

*Fichier > Outils de renommage > Sélectionner les noms incorrects* marque chaque fichier du panneau dont *Nettoyer
les noms* changerait le nom : un nom qui n'est pas de l'UTF-8 valide, un nom écrit sous une forme Unicode
décomposée, un nom contenant un caractère de contrôle, et les noms qui ne diffèrent d'un autre que par les
majuscules. `Alt+A` avec *Nettoyer les noms* coché les renomme ensuite.

## Suppression

`F8`, ou `Del` lorsque la ligne de commande est vide, supprime la sélection après confirmation. `Shift+F8`,
`Shift+Del` ou *Fichier > Supprimer un seul fichier* supprime le fichier sous le curseur, quels que soient les
fichiers marqués.

![La boîte Supprimer demandant s'il faut supprimer un fichier, avec l'option Suppr. récursive](shots/erase.svg)

- *Suppr. récursive* supprime les répertoires avec tout leur contenu sans demander pour chacun.
- *Mettre à la corbeille* est affiché lorsque la [Corbeille](drives.md#la-corbeille) est utilisée. Décochée, les
  fichiers sont supprimés définitivement.

Sans *Suppr. récursive*, une question est posée pour un répertoire qui n'est pas vide, et pour les fichiers dans
lesquels vous ne pouvez pas écrire ; chaque question peut recevoir une réponse valant pour tous les suivants. Les
questions posées sont définies à la page [Confirmations](settings.md#confirmations) des réglages.

Une longue suppression peut être envoyée à l'arrière-plan, comme une copie.

## Annulation

`Ctrl+Z`, ou *Fichier > Annuler l'opération*, annule la dernière opération sur les fichiers, et un nouvel appui
celle d'avant, jusqu'à cinquante. Il indique ce qu'il s'apprête à faire et demande d'abord confirmation.

| Opération | Ce que fait l'annulation |
|---|---|
| Une copie, `F5` ou un collage | Retire ce que la copie a créé, mais seulement les fichiers qui n'ont pas changé depuis : vers la Corbeille sur le disque, définitivement ailleurs |
| Un déplacement, `F6` ou un couper-coller | Remet les fichiers à leur place |
| Un renommage, `F6`, `Alt+F6`, `Shift+F6` ou `Alt+A` | Redonne les anciens noms |
| Une suppression vers la [Corbeille](drives.md#la-corbeille) | Restaure les fichiers depuis la Corbeille |
| Le nouveau répertoire créé par `F7` | Le retire, s'il est toujours vide |

Un fichier remplacé par une copie ou un déplacement est perdu définitivement, et la question indique combien il y
en avait. Une suppression définitive, les attributs et les liens ne peuvent pas être annulés, pas plus qu'une copie
ou un déplacement vers ou depuis une archive. La liste des opérations dure jusqu'à ce que Navigator se termine et
est partagée par toutes les fenêtres du gestionnaire de fichiers. Tant que la ligne de commande contient du texte,
`Ctrl+Z` est laissé à la ligne de commande.

## Attributs des fichiers

`Alt+E` modifie les attributs de la sélection. Seul ce que vous modifiez est appliqué, de sorte que les fichiers
qui diffèrent sur d'autres points conservent leurs différences. *Récursif* applique aussi la modification à tout ce
que contiennent les répertoires.

![La boîte Attributs de fichier à sa page Mode : les bits de permission, le mode octal, l'utilisateur, le groupe et la date](shots/file-attributes.svg)

- *Mode* contient les permissions : une grille lecture, écriture et exécution pour le propriétaire, le groupe et
  les autres, la même chose sous forme de nombre octal, le propriétaire et le groupe, ainsi que la date et l'heure.
  Dans la grille, `R`, `W` et `X` cochent une ligne entière.
- *ACL* liste les entrées de contrôle d'accès au-delà du mode, et permet d'en ajouter, d'en modifier et d'en
  retirer.
- *Xattrs* liste les attributs étendus.
- *Indicateurs* contient les indicateurs du système de fichiers, tels qu'immuable et ajout seul.

Une case qui affiche `?` signifie que les fichiers diffèrent sur ce point ; n'y touchez pas pour garder chaque
fichier tel qu'il est.

### Entrées ACL

*Ajouter* et *Modifier* à la page *ACL* ouvrent une entrée. *Type* indique si elle désigne un utilisateur ou un
groupe, *Nom* choisit lequel, et les *Droits* sont *Lecture*, *Écriture* et *Exéc.*. *Par défaut, hérité par les
nouveaux* en fait une entrée par défaut d'un répertoire : ce qui est créé dans le répertoire en hérite.

### Attributs étendus

*Ajouter* et *Modifier* à la page *Xattrs* ouvrent un attribut, son *Nom* et sa *Valeur*. Une valeur est du texte,
ou `0x` suivi de chiffres hexadécimaux, ou `0s` suivi de base64. Des guillemets autour d'une valeur la gardent sous
forme de texte.

## Liens

`Shift+F5` crée des liens vers la sélection dans le répertoire que vous indiquez.

![La boîte Créer un lien : où va le lien, symbolique ou physique, et l'option Lien relatif](shots/links.svg)

- *Lien symbolique* crée un petit fichier contenant le chemin de l'original. Il peut pointer vers un répertoire,
  et vers un autre disque.
- *Lien physique* donne à un fichier un second nom. Cela ne fonctionne que pour des fichiers, et seulement sur le
  même système de fichiers.
- *Lien relatif* écrit le chemin relativement au lien, de sorte que le lien et l'original peuvent être déplacés
  ensemble. Cela ne s'applique qu'aux liens symboliques.

*Fichier > Liens* en propose davantage : modifier la cible d'un lien, rendre des liens relatifs ou absolus, marquer
les liens rompus, et afficher tous les noms d'un fichier lié physiquement.

### Changer la cible des liens

*Fichier > Liens > Modifier la cible du lien* modifie les liens symboliques sélectionnés.

- Avec un seul lien sélectionné, une ligne contient sa cible pour que vous la modifiiez. *Lien relatif* écrit la
  nouvelle cible relativement au lien.
- Avec plusieurs, *Rechercher* et *Remplacer par* changent la même partie de chaque cible, ce dont a besoin une
  arborescence qui a été déplacée.

*Rendre relatif* et *Rendre absolu* réécrivent la cible de chaque lien sélectionné dans l'autre forme, en
atteignant le même fichier. *Sélectionner les liens rompus* marque chaque lien du panneau qui ne pointe nulle part :
ceux marqués `!` dans la liste lorsqu'elle n'affiche pas d'icônes.

### Tous les noms d'un fichier

Un fichier ayant des liens physiques a plusieurs noms, éventuellement dans des répertoires différents. *Fichier >
Liens > Afficher les liens physiques* trouve tous les noms que possède le fichier sous le curseur sur son système
de fichiers et les liste dans le panneau, comme [Rechercher des fichiers](panels.md#rechercher-des-fichiers) liste ce qu'il a
trouvé ; `Enter` sur `..` revient en arrière. Les répertoires que vous n'avez pas le droit de lire sont ignorés,
si bien que l'on peut trouver moins de noms que le fichier n'en a. La colonne *Liens* de la vue détaillée indique
combien de noms a un fichier.

## Découper et combiner

*Fichier > Découper/combiner* agit sur le fichier sous le curseur, et le nom du fichier détermine laquelle des deux
opérations est faite.

### Découpage

Tout fichier ordinaire est découpé en parties nommées `NAME.001`, `NAME.002` et ainsi de suite, dans le répertoire
que vous indiquez.

![La boîte Découper un fichier : où vont les parties, la taille d'une partie, et l'option du fichier de somme de contrôle](shots/split.svg)

- *Taille part.* est la taille de chaque partie : un nombre d'octets, ou un nombre suivi de `K`, `M` ou `G`, comme
  `100M` ou `1.44M`.
- *Écrire un fichier de somme (.crc)* écrit aussi `NAME.crc`, qui contient le nom, la taille et la somme de
  contrôle du fichier. Grâce à lui, le fichier recombiné peut être vérifié.

Un fichier qui n'est pas plus grand qu'une partie n'est pas découpé. Total Commander, Double Commander et 7-Zip
savent combiner ces parties.

### Combinaison

Sur une partie (`NAME.001`) ou sur le `NAME.crc` d'un ensemble, la commande reconstitue le fichier dans le
répertoire que vous indiquez. Elle lit les parties dans l'ordre jusqu'à ce que l'une manque. Avec un fichier `.crc`,
elle vérifie aussi le résultat ; si la somme de contrôle ne correspond pas, le fichier est conservé et vous en êtes
averti.

## Encodage et décodage UU

L'encodage UU transforme n'importe quel fichier en texte brut qui peut être envoyé là où seul du texte est accepté.

### Encodage

`Ctrl+F7` encode le fichier sous le curseur dans `NAME.uue`. Un gros fichier est écrit en sections, un fichier par
section.

![La boîte Encodage UU : le fichier à écrire, les préfixes, le niveau de somme de contrôle, les lignes par section et les fins de ligne](shots/uu-encode.svg)

- *Préfixes* ajoute des lignes avant les données : la date et l'heure du fichier, la table de caractères utilisée,
  et des statistiques.
- *Niveau de somme* ajoute des sommes de contrôle pour que les dégâts puissent être détectés au décodage : aucune,
  pour le fichier entier, pour chaque section, pour chaque ligne, ou celle sur 64 bits.
- *Lignes par section* est le nombre de lignes de données placées dans une section.
- *Format de la cible* choisit comment les lignes se terminent : comme sous DOS ou comme sous UNIX.

### Décodage

`Ctrl+F8` décode le fichier sous le curseur dans le répertoire que vous indiquez. Un même fichier peut contenir
plusieurs fichiers encodés et leurs sections dans n'importe quel ordre.

- *Vérifier les fichiers existants* demande avant de remplacer un fichier déjà présent.
- *Afficher les erreurs* affiche chaque erreur trouvée dans les données.
- *Conserver les fichiers abîmés* écrit un fichier même lorsque ses données ont été endommagées.

## Sommes de contrôle

Une liste de sommes de contrôle contient une empreinte de chaque fichier, pour que les fichiers puissent être
vérifiés plus tard à la recherche de dégâts ou de modifications.

![La boîte Calculer les sommes de contrôle : cinq algorithmes, une seule liste ou une liste par fichier, et le nom de la liste](shots/checksums.svg)

*Fichier > Encodage > Sommes de contrôle > Calculer* calcule l'empreinte des fichiers marqués, et de tout ce que
contient un répertoire marqué.

- *Algorithme* est *MD5*, *SHA-1*, *SHA-256*, *SHA-512* ou *BLAKE2b*.
- *Une seule liste* écrit une liste, nommée dans la ligne *Fichier liste*. *Chaque fichier sa liste* écrit une
  liste à côté de chaque fichier.

*Vérifier* lit les listes marquées, ou la liste sous le curseur, recalcule l'empreinte des fichiers qu'elles
nomment et indique combien correspondent. Les fichiers qui ne correspondent pas, ou qui sont absents, sont listés
sous *Problèmes*.

Les listes sont celles qu'écrivent et vérifient `md5sum`, `sha256sum` et leurs semblables, de sorte que chacun peut
vérifier les listes de l'autre. L'algorithme d'une liste se déduit de son nom, comme `.sha256sum`, `.sha256` ou
`SHA256SUMS`, et sinon de la longueur de ses empreintes.

## Chiffrement

*Fichier > Encodage > Chiffrement* chiffre et déchiffre des fichiers avec GnuPG (`gpg`) ou `age`. Un programme qui
n'est pas installé est grisé.

![La boîte Chiffrer des fichiers : le programme, une phrase secrète ou les clés des destinataires, et deux options](shots/encryption.svg)

*Chiffrer* agit sur les fichiers marqués, et sur tout ce que contient un répertoire marqué. Chaque fichier est écrit
à côté de lui-même sous le nom `NAME.gpg` ou `NAME.age`.

- *Programme* est *GnuPG (gpg)* ou *age*.
- *Chiffrer avec* une *Phrase secrète*, tapée deux fois, ou avec les *Clés des destinataires*. Les destinataires
  sont séparés par des espaces : identifiants ou empreintes de clés pour gpg, clés ou fichiers de clés pour age.
  *Clés* choisit parmi les clés de gpg.
- *Texte ASCII (armure)* écrit les fichiers chiffrés sous forme de texte ; gpg les nomme `NAME.asc`.
- *Supprimer les originaux* supprime chaque fichier une fois sa copie chiffrée écrite.

*Déchiffrer* agit sur les fichiers chiffrés marqués, ou sur celui sous le curseur, et réécrit chacun à côté de
lui-même sous son nom sans l'extension. Une phrase secrète n'est demandée que lorsqu'un fichier en a besoin, et une
seule fois pour tous.

## Convertir le texte

*Fichier > Encodage > Convertir le texte* réécrit les fichiers texte marqués, ou celui sous le curseur, dans un
autre encodage ou avec d'autres fins de ligne. Chaque fichier est modifié sur place.

![La boîte Convertir des fichiers texte : l'encodage à écrire, comment lire les autres fichiers, et les fins de ligne](shots/convert-text.svg)

- *Encodage* est l'encodage dans lequel les fichiers sont écrits.
- *Lire le non-UTF-8 en* est l'encodage supposé pour un fichier qui n'est pas en UTF-8 et n'a pas d'indicateur
  d'ordre des octets (BOM). Si aucun n'est choisi, un tel fichier n'est pas touché.
- *Fins de ligne* : *Garder l'existant*, *LF (Unix)*, *CRLF (DOS, Windows)* ou *CR (ancien Mac)*.
- *Conserver les dates* redonne à chaque fichier réécrit la date qu'il avait.

Un fichier qui semble binaire, un fichier dont l'encodage choisi ne peut pas écrire le texte, et un très gros
fichier ne sont pas touchés, et la raison vous est indiquée. Un fichier qui ressortirait inchangé n'est pas écrit.

## Ouvrir avec

*Fichier > Ouvrir avec* ouvre le fichier sous le curseur dans l'une des applications du bureau, choisie dans une
liste de celles qui gèrent son type, l'application habituelle en premier.

- *Autres applications* liste toutes les autres applications installées.
- *Par défaut* choisit l'application dans laquelle le type s'ouvrira désormais, et n'ouvre rien.
- *Commande* demande une ligne de commande de votre choix. `!.!` y représente le fichier ; sans lui, le nom du
  fichier est ajouté à la fin. La commande s'exécute dans la console, et chaque extension garde un historique des
  commandes utilisées.

Cela nécessite `gio` du bureau ou les outils de KDE ; voir *Intégration au bureau* à la page
[Communications](settings.md#communications) des réglages. Un fichier situé sur un serveur est d'abord récupéré. Ce
qu'une application modifie n'est pas renvoyé ; ce que modifie une *Commande* l'est, une fois la commande terminée.

`Enter` sur un fichier qu'aucune entrée de `extensions.ini` ne prend en charge l'ouvre aussi dans l'application du
bureau, tant que *Autres fichiers vers le bureau* est coché à la page [Panneaux](settings.md#panneaux-de-fichiers).

## Imprimer

`Ctrl+F9`, ou *Fichier > Imprimer*, imprime les fichiers sélectionnés après confirmation. Ils sont envoyés à
l'imprimante du système via `lp`, ou `lpr` lorsqu'il n'y a pas de `lp`, qui impriment sur `$PRINTER` ou sur
l'imprimante par défaut. Les répertoires sont ignorés, et chaque fichier est démarqué une fois envoyé à
l'imprimante. L'éditeur imprime son texte avec `F8`.
