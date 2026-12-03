# Panneaux

Le gestionnaire de fichiers affiche deux panneaux côte à côte, chacun listant les fichiers d'un répertoire. L'un
d'eux est actif : il porte la barre du curseur, les commandes agissent sur ses fichiers et proposent en général le
répertoire de l'autre panneau comme destination du résultat.

![Un panneau : les répertoires d'abord, puis les fichiers avec leur taille, et trois lignes sur le fichier sous le curseur](shots/panel.svg)

## Se déplacer

| Touche | Action |
|---|---|
| `Tab` | Passer à l'autre panneau |
| `Up`, `Down`, `PgUp`, `PgDn`, `Home`, `End` | Déplacer le curseur |
| `Enter` | Entrer dans un répertoire ou une archive, lancer un programme, ou ouvrir un fichier |
| `Backspace`, `Ctrl+PgUp` | Aller au répertoire parent |
| `Ctrl+\` | Aller au répertoire racine |
| `Ctrl+R` | Relire le répertoire |
| `Alt+Backspace` | Lister les répertoires où vous êtes passé |
| `Alt+=` | Afficher le même répertoire dans l'autre panneau |
| `Ctrl+U` | Intervertir les deux panneaux |

Taper des lettres écrit sur la ligne de commande sous les panneaux ; voir [la ligne de commande](console.md).

Un panneau relit son répertoire de lui-même quand quelque chose y change.

## Vues

`Ctrl+Y` passe par trois vues d'un panneau :

![Un panneau en vue détaillée : le nom, la taille, les attributs et la date de chaque fichier en colonnes](shots/panel-detailed.svg)

- *Simple* : les noms et les tailles.
- *Détaillé* : les noms avec la taille, les attributs, le propriétaire et la date en colonnes. `Alt+K` choisit les
  colonnes.
- *Liste* : les noms seuls, sur plusieurs colonnes.

Dans les vues simple et détaillée, `Left` et `Right` font défiler les noms longs. Dans la vue détaillée, un clic sur
le titre d'une colonne trie selon cette colonne, et un second clic inverse l'ordre.

`Ctrl+H` affiche ou masque les fichiers cachés, et `Alt+I` affiche ou masque les lignes sous la liste.

## Tri

`Alt+B` choisit l'ordre d'un panneau : par nom, extension, taille, date, attributs, propriétaire ou type, dans un
sens ou dans l'autre, ou sans tri. Les répertoires sont listés avant les fichiers.

## Marquer des fichiers

Les commandes agissent sur les fichiers marqués, ou sur le fichier sous le curseur quand aucun n'est marqué.

| Touche | Action |
|---|---|
| `Ins`, ou `Space` quand la ligne de commande est vide | Marquer ou démarquer le fichier et descendre |
| `Gray +` | Marquer les fichiers qui correspondent à un masque |
| `Gray -` | Démarquer les fichiers qui correspondent à un masque |
| `Gray *` | Inverser les marques |
| `Ctrl+A` | Tout marquer |

À la souris, le bouton du milieu marque un fichier, et le faire glisser marque chaque fichier survolé. `Shift` ou
`Ctrl` avec un clic gauche marque du curseur jusqu'au fichier cliqué.

Les lignes sous la liste indiquent combien de fichiers sont marqués et leur taille totale.

## Recherche rapide

`Ctrl+S` lance une recherche par nom : tapez les premières lettres et le curseur va au premier nom qui commence par
elles. `Ctrl+S` à nouveau va au suivant. `Esc` termine la recherche ; toute autre touche la termine et fait ce
qu'elle fait d'habitude, si bien que `Enter` entre directement dans le répertoire trouvé.

## Copier par le presse-papiers

`Ctrl+C` copie la sélection et `Ctrl+X` la coupe ; `Ctrl+V` dans un autre répertoire y colle les fichiers, en
posant les mêmes questions que [Copier et déplacer](file-operations.md#copier-et-déplacer). `Esc` oublie les fichiers.
Ces touches agissent sur le panneau tant que la ligne de commande est vide.

## L'autre côté

Le côté qui n'est pas actif peut afficher autre chose à la place du panneau :

| Touche | Ce qu'il affiche |
|---|---|
| `Ctrl+T` | Une arborescence des répertoires |
| `Ctrl+Q` | Une vue rapide du fichier sous le curseur |
| `Ctrl+L` | Des [informations](#le-panneau-dinformations) sur le répertoire, le disque et le fichier sous le curseur |

La même touche remet le panneau. `Ctrl+F1` et `Ctrl+F2` masquent le côté gauche et le côté droit, `Ctrl+P` masque
le côté qui n'est pas actif, et `Alt+Left` et `Alt+Right` déplacent le séparateur entre les côtés.

`Alt+F12` passe aux colonnes Miller : une rangée de colonnes étroites, une pour chaque répertoire du chemin, avec un
aperçu de ce qui est sous le curseur.

![Les colonnes Miller : le répertoire src, le répertoire navkit qu'il contient avec widget.py sous le curseur, et le début du texte de widget.py](shots/miller.svg)

## Le panneau d'informations

`Ctrl+L` met des informations sur le panneau actif à la place de l'autre panneau, et `Ctrl+L` à nouveau remet le
panneau. Il suit le panneau actif à mesure que vous vous déplacez :

![Le panneau d'informations : le répertoire et ses totaux, le fichier sous le curseur avec son type, sa taille, ses dates, ses attributs, son propriétaire et ses liens, la taille du disque, son espace libre et son étiquette, et la mémoire](shots/info-panel.svg)

- le nom du répertoire, le nombre de fichiers qu'il contient et leur taille ;
- le fichier sous le curseur : son type, sa taille, ses dates, ses attributs, son propriétaire, son nombre de liens
  et son inode. Une image, un son, une vidéo, un PDF et un programme en ont davantage : leur taille en pixels, leur
  durée, leurs flux, leurs pages ou les bibliothèques dont un programme a besoin. Ce qu'obtiennent un son ou une
  vidéo nécessite `ffprobe` de FFmpeg ;
- le système de fichiers où se trouve le répertoire : sa taille, l'espace libre, et son périphérique ou son
  étiquette. Sur un serveur, le serveur et la manière dont la connexion est établie ; dans une archive, l'archive ;
- la mémoire de l'ordinateur, ce que les programmes peuvent encore utiliser, et ce que Navigator lui-même occupe ;
- le fichier d'informations du répertoire, `DirInfo` ou `File_ID.DIZ`, s'il y en a un.

Quand il y a plus que ce qui tient, `Tab` y fait passer le clavier pour le faire défiler avec les flèches, `PgUp`
et `PgDn` ; la molette de la souris le fait défiler aussi. La page [Panneau d'infos](settings.md#panneau-dinfos) des
réglages choisit les lignes affichées.

## Plus d'un gestionnaire de fichiers

`Ctrl+F3` ouvre une autre fenêtre de gestionnaire de fichiers. Voir [Fenêtres](windows.md) pour passer d'une
fenêtre à l'autre.

## Masques de fichiers

Plusieurs boîtes acceptent un masque de fichiers. Un masque est un ou plusieurs motifs séparés par `;`, où `*`
représente n'importe quel texte et `?` n'importe quel caractère unique. Un motif qui commence par `-` exclut ce
qu'il désigne, et c'est le dernier motif correspondant à un nom qui décide : `*;-*.bak` désigne tous les fichiers
sauf les sauvegardes.

## Options du panneau

`Alt+S`, ou *Panneau > Réglage du panneau*, règle la manière dont le panneau actif liste ses fichiers. Les mêmes
choix pour chaque nouveau panneau se trouvent sur la page *Panneaux par défaut* des
[réglages](settings.md#panneaux-par-défaut).

- *Trier par* choisit l'ordre : par nom, extension, taille, date, attributs, propriétaire ou type, ou sans tri.
  *Ordre inversé* le renverse.
- *Taille des répertoires* calcule la taille de chaque répertoire et l'affiche.
- *Fichier courant*, *Fichiers sélectionnés*, *Totaux* et *Espace libre* choisissent les lignes affichées sous la
  liste.
- *Colorer les fichiers* colore les fichiers selon leur type.
- *Exécutables d'abord* et *Archives d'abord* listent ces fichiers avant les autres.
- *Masque* limite le panneau aux fichiers qui correspondent à un [masque](#masques-de-fichiers).

## Filtre

`Alt+Del`, ou *Panneau > Sélection > Filtre avancé*, choisit les fichiers que le panneau affiche d'après leurs
extensions. La boîte liste `*` et un masque pour chaque extension trouvée dans le répertoire.

![La boîte Filtre : un masque pour chaque extension du répertoire, deux d'entre eux marqués](shots/filter.svg)

- `Space` ou `Ins` marque un masque et passe au suivant. `+` les marque tous, `-` aucun, et `*` inverse les
  marques.
- *Afficher* fait afficher au panneau les masques marqués, ou celui sous le curseur quand aucun n'est marqué.
- *Masquer* les fait exclure par le panneau.
- *Fermer* ferme la boîte. Elle reste ouverte après *Afficher* et *Masquer*, ce qui permet de continuer à choisir.

Choisir `*` affiche de nouveau tout.

## Rechercher des fichiers

`Alt+F7`, ou *Fichier > Chercher*, recherche des fichiers par nom et par contenu.

![La boîte Rechercher des fichiers : un masque de fichiers, le texte à trouver, les options et la portée](shots/find-file.svg)

- *Fichiers* indique les noms à chercher. Un simple mot sans `*` ni point trouve tous les noms qui commencent par
  lui.
- *Texte cherché* limite la recherche aux fichiers qui contiennent le texte. Laissez-le vide pour chercher par nom
  seulement.

### Options

- *Recherche avancée* applique aussi les limites définies avec le bouton *Options*.
- *Respecter la casse* distingue les majuscules des minuscules dans le texte.
- *Recherche récursive* cherche aussi dans les sous-répertoires.
- *Mots entiers* ignore le texte qui fait partie d'un mot plus long.
- *Expression régulière* lit le texte comme une expression régulière, appliquée sur plusieurs lignes.

### Portée

- *Disque entier* cherche sur tout le disque où se trouve le panneau.
- *Répertoire courant* cherche dans le répertoire du panneau.
- *Tous les disques* cherche sur tous les disques.

### Les résultats

Les fichiers trouvés sont listés dans le panneau, intitulé *Recherche* suivi du masque. Vous pouvez les afficher,
les modifier, les copier et les supprimer comme tout autre fichier ; la ligne sous le panneau indique le
répertoire de chacun. `Enter` sur `..` revient au répertoire d'où vous avez lancé la recherche.

### Recherche avancée

Le bouton *Options* définit des limites qui s'appliquent tant que *Recherche avancée* est coché :

- *Date postérieure à* et *Date antérieure à* limitent les fichiers selon la date de leur modification. Les dates
  s'écrivent année-mois-jour, comme `2026-01-31`.
- *Taille supérieure à* et *Taille inférieure à* les limitent selon leur taille.
- *Type* les limite aux exécutables, aux liens symboliques, aux fichiers cachés, aux fichiers en lecture seule ou
  aux liens rompus.

*Vider tout* retire toutes les limites.

### Remplacer dans les fichiers

`Alt+Shift+F7` ouvre la même boîte avec une ligne de plus, *Remplacer par*. Elle trouve les fichiers de la même
façon et remplace le texte dans chacun d'eux.

## Créer un fichier liste

`Alt+L`, ou *Panneau > Créer un fichier liste*, écrit les noms des fichiers marqués dans un fichier texte.

![La boîte Créer un fichier liste : le nom de la liste, une action pour chaque fichier et deux options](shots/make-list.svg)

- *Nom fichier* est le fichier à écrire. S'il existe déjà, il vous est demandé s'il faut le remplacer ou ajouter à
  sa fin.
- *Action*, quand elle est remplie, fait de la liste un script : une ligne par fichier, avec le nom du fichier
  inséré dans le texte que vous donnez. Plusieurs lignes par fichier se séparent par `;`.
- *Enregistrer les chemins dans la liste* écrit le chemin complet de chaque fichier, pas seulement son nom.
- *Déterminer auto. les chemins utiles* n'écrit un chemin que pour un fichier qui n'est pas dans le répertoire du
  fichier liste lui-même.

Dans une action, les signes suivants représentent des parties du nom de chaque fichier :

| Vous écrivez | Cela devient |
|---|---|
| `!` | Le nom sans son extension |
| `.!` | L'extension, avec son point |
| `!\` | Le répertoire du fichier, terminé par `/` |
| `!/` | Le répertoire du fichier, sans le `/` final |
| `!!` | Un `!` |

Une action qui ne contient aucun de ces signes reçoit le nom du fichier ajouté à sa fin : `cp` devient `cp name`.

## Sélectionner un groupe

`Gray +` marque les fichiers du panneau qui correspondent à un [masque de fichiers](#masques-de-fichiers), et `Gray -` les
démarque. Ce sont aussi *Sélectionner un groupe* et *Désélectionner un groupe* dans le menu *Panneau*.

![La boîte Sélectionner, avec un masque de fichiers et l'option Sauf le masque](shots/select-group.svg)

*Sauf le masque* inverse le masque : ce sont les fichiers qui n'y correspondent pas qui sont marqués ou démarqués.

## Réglage des colonnes

`Alt+K`, ou *Panneau > Réglage des colonnes*, choisit ce que la vue détaillée affiche à côté de chaque nom :
*Taille*, *Attributs*, *Liens*, *Propriétaire* et *Date*.

![La boîte Réglage des colonnes, avec Taille et Date cochés](shots/columns-setup.svg)

- *OK* affiche les colonnes cochées.
- *Réduit* affiche les noms seuls.
- *Complet* affiche toutes les colonnes sauf *Liens*.

Les colonnes avec lesquelles démarre un nouveau panneau se trouvent sur la page [Colonnes](settings.md#colonnes)
des réglages.

## Rechercher les doublons

*Panneau > Rechercher les doublons* cherche sous le répertoire du panneau les fichiers au contenu identique et les
liste dans le panneau, comme le fait une recherche.

![La boîte Rechercher les doublons : un masque de fichiers pour les images, une taille minimale, et Chercher dans les sous-répertoires coché](shots/find-duplicates.svg)

- *Fichiers* choisit les fichiers à comparer.
- *Taille minimale* exclut les fichiers plus petits.
- *Chercher dans les sous-répertoires* cherche aussi dans les répertoires en dessous.

Les groupes qui gaspillent le plus de place viennent en premier, et les fichiers d'un groupe restent ensemble quel
que soit le tri du panneau. Rien n'est marqué : marquez les copies dont vous ne voulez pas et supprimez-les avec
`F8`. Les liens symboliques sont ignorés, et deux noms d'un même fichier liés physiquement ne comptent pas comme des
doublons.

## Lister une commande

`Alt+Y`, ou *Panneau > Lister une commande*, exécute une commande shell dans le répertoire du panneau et affiche
les fichiers qu'elle imprime, un nom de fichier par ligne, comme liste du panneau. C'est fait pour les commandes
qui répondent à la question « quels fichiers ? » :

![La boîte Commande vers panneau avec git ls-files --modified tapé](shots/panelize.svg)

```sh
git ls-files -m
grep -l TODO *.py
```

Une ligne de commande qui commence par `|` fait la même chose sans la boîte.

## Historique des répertoires

`Alt+BkSp`, ou *Panneau > Historique des répertoires*, liste les répertoires où les panneaux sont allés, le plus
récent d'abord. *Aller* ouvre celui sous le curseur dans le panneau actif, et *Supprimer* le retire de la liste.

![La boîte Historique des répertoires : sept répertoires, le plus récemment visité d'abord, et les boutons Aller, Supprimer et Annuler](shots/directory-history.svg)

## Mémoriser un répertoire

*Panneau > Mémoriser pour ce répertoire* conserve l'ordre de tri, la vue et le masque de fichiers que le panneau
affiche maintenant, et les utilise chaque fois qu'un panneau se trouve dans ce répertoire. *Aussi ses
sous-répertoires* affiche de la même façon tous les répertoires en dessous, sauf ceux qui sont mémorisés pour
eux-mêmes.

*Liste des répertoires mémorisés* affiche les répertoires mémorisés. `Enter` va à l'un d'eux, et `Del` l'oublie.
