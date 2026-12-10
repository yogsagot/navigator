# La visionneuse

`F3` affiche le fichier sous le curseur sans le modifier. Elle s'ouvre aussitôt, quelle que soit la taille du fichier.

![La visionneuse sur un fichier Python, son texte en couleurs, la position dans le fichier sur le cadre du bas](shots/viewer.svg)

## Touches

| Touche | Effet |
|---|---|
| `Up`, `Down`, `PgUp`, `PgDn` | Faire défiler |
| `F2` | Replier les lignes longues, ou cesser de les replier |
| `F4` | Passer du mode texte au mode hexa et au mode vidage |
| `F5` | Aller à une adresse |
| `F6` | Changer le filtre de caractères |
| `F7` | Rechercher ; `Shift+F7` recherche à nouveau, `Ctrl+F7` en arrière |
| `Shift+F3` | Afficher un fichier Markdown, HTML ou semblable mis en forme, ou en tant que source |
| `Shift+F4` | Modifier le fichier |
| `Shift+F5` | Enregistrer le fichier sous un autre nom |
| `Shift+F6` | Choisir l'encodage dans lequel le texte est lu |
| `Ctrl+T` | Suivre la fin d'un fichier qui grandit |
| `Ctrl+G` | N'afficher que les lignes qui contiennent un texte |
| `Alt+PgDn` | Lister les fichiers déjà visualisés |
| `Esc`, `F3` | Fermer la visionneuse |

![Le même fichier en mode hexa : le décalage, les octets et les caractères qu'ils représentent](shots/viewer-hex.svg)

Les mêmes commandes se trouvent dans le menu *Voir*, qui figure sur la barre de menus tant qu'une visionneuse est
ouverte.

En mode hexa, vous pouvez modifier des octets : tapez des chiffres hexadécimaux par-dessus, ou appuyez sur `Tab` et
tapez des caractères. `Shift+F2` écrit les modifications dans le fichier.

## Ouvrir un fichier

| Touche ou entrée | Effet |
|---|---|
| `F3`, *Fichier > Voir > Tel quel* | Affiche le fichier sous le curseur de la manière qui convient le mieux à son type, voir ci-dessous |
| `Alt+F3`, *Fichier > Voir > Vue alternative* | L'affiche dans la visionneuse de Navigator, jamais en tableau, en archive ou avec le programme de `viewers.ini` |
| *Fichier > Voir > En texte*, *En hexa* | Ouvre la visionneuse en mode texte ou en mode hexa |
| *Fichier > Voir > En base de données* | Ouvre un fichier dBase ou SQLite en [tableau](#tableaux), quel que soit son nom |
| *Fichier > Voir > En feuille de calcul* | Ouvre un fichier CSV ou TSV en tableau |
| *Fichier > Voir > Ouvrir* | Affiche un fichier que vous choisissez dans une [boîte de fichiers](dialogs.md#choisir-un-fichier), sans avoir besoin du gestionnaire de fichiers |
| `Alt+PgDn` | Affiche un fichier pris dans la liste des fichiers déjà visualisés |

`F3` ouvre un fichier dBase, SQLite ou CSV en tableau et entre dans une archive, comme le fait `Enter`. Sinon, quand
`viewers.ini` désigne un programme pour le fichier, c'est ce programme qui l'affiche ([associations de
fichiers](user-menu.md#associations-de-fichiers)) ; à défaut, c'est la visionneuse de Navigator. Quand *Visionneuse
interne* est décochée sur la page [Système](settings.md#système) des réglages, `F3` lance le programme de
`viewers.ini`, sinon `$PAGER`.

`F3` sur un répertoire calcule la taille de tout ce qu'il contient.

## Ce qui est affiché à part

Certains fichiers sont affichés autrement que comme leur texte. `Shift+F3`, ou *Voir > Vue mise en forme*, bascule
entre cet affichage et le texte du fichier lui-même ; une marque sur le cadre du bas, comme `{Markdown}`, est barrée
tant que vous voyez le texte, et un clic dessus bascule aussi.

![Un fichier Markdown affiché comme une page : un titre souligné, un paragraphe, une liste à puces et un tableau, et {Markdown} sur le cadre du bas](shots/markup-view.svg)

- **Markdown et HTML** sont affichés comme une page : titres, listes, tableaux, citations et
  blocs de code mis en page, et paragraphes répartis sur la largeur de la fenêtre. Votre terminal peut ouvrir un
  lien de la page. La recherche avec `F7` porte sur le texte du fichier lui-même et montre l'endroit sur la page.
- Avec l'[extension](plugins.md) *documents*, **les fichiers reStructuredText, EPUB, Word et OpenDocument** sont eux aussi affichés
  comme une page, et **un PDF** comme son texte, page par page : les images qu'il contient sont omises, et `F7` ne
  trouve pas le texte d'un PDF, qui est compressé dans le fichier.
- **L'art ANSI** (`.ans`) est peint dans ses propres couleurs, tel qu'un écran DOS ou un BBS le dessinait : ses blocs
  et ses traits de la page de code 437, ses seize couleurs VGA et ses déplacements du curseur. `Shift+F3` affiche
  plutôt ses codes d'échappement.
- **Une image** est dessinée en tant qu'image sur un terminal capable d'en dessiner, au moyen du protocole graphique
  de kitty ou de sixel. La plupart des types d'image nécessitent le paquet Python Pillow
  (`pip install navigator-fm[images]`) ; sans lui, seul un PNG est dessiné, et seulement sur kitty. Ailleurs, ce
  sont les octets de l'image qui sont affichés. `--graphics` sur la [ligne de
  commande](command-line.md#couleurs-et-caractères) indique ce dont le terminal est capable quand le lui demander
  échoue.
- **JSON, YAML, TOML, XML et les listes de propriétés** s'ouvrent en texte, et `Shift+F3` les affiche sous forme
  d'[arbre de données](#larbre-de-données).
- **Les fichiers dBase, SQLite et CSV** s'ouvrent en [tableau](#tableaux) d'enregistrements, dans une fenêtre à part.

Un fichier de plus de 4 Mo, ou une image de plus de 64 Mo, est affiché comme son texte. Les réglages
[Types de vue](settings.md#types-de-vue) indiquent quels types sont affichés à part, et selon quels masques de
fichiers.

## Visualisation rapide

`Ctrl+Q` affiche le fichier sous le curseur à la place de l'autre panneau, et suit le curseur quand il se déplace.
`Tab` fait passer le clavier dans la vue, où les touches de la visionneuse fonctionnent.

![La visualisation rapide à la place du panneau de droite : le texte du fichier LICENSE sous le curseur du panneau de gauche](shots/quick-view.svg)

## Recherche

`F7` recherche dans le fichier. `Shift+F7` recherche à nouveau et `Ctrl+F7` recherche en arrière.

![La boîte Rechercher de la visionneuse : le texte, le même texte en octets hexadécimaux, les options et la direction](shots/viewer-find.svg)

- *Rechercher* est le texte à chercher. *Hexa* est la même recherche écrite en octets, en chiffres hexadécimaux ;
  tapez dans la ligne qui convient le mieux à ce que vous cherchez.
- *Respecter la casse* distingue les majuscules des minuscules.
- *Mots entiers* ignore le texte là où il fait partie d'un mot plus long.
- *Direction* : *En avant* vers la fin du fichier, ou *En arrière* vers son début.

La recherche dans un gros fichier affiche sa progression, et *Arrêter*, `Esc` ou `Enter` y met fin.

## Aller à une adresse

`F5` en mode hexa demande une *Adresse*, une position dans le fichier écrite en hexadécimal, et affiche le fichier à
partir de là.

## Filtrer les lignes

`Ctrl+G`, ou *Voir > Filtrer les lignes*, n'affiche que les lignes qui contiennent un texte.

![La boîte Filtrer les lignes : le texte error, et les options Expression régulière, Respecter la casse et Inverser](shots/filter-lines.svg)

- *Expression régulière* prend le texte comme une expression régulière.
- *Respecter la casse* distingue les majuscules des minuscules.
- *Inverser (lignes non correspondantes)* affiche les lignes qui ne le contiennent pas.

## L'arbre de données

`Shift+F3` sur un fichier JSON, YAML, TOML, XML ou de liste de propriétés affiche ses données sous forme d'arbre, et
`Shift+F3` à nouveau revient au texte. La ligne du bas est le chemin du nœud sous le curseur.

![L'arbre de données d'un fichier JSON : ses clés et ses valeurs, les branches panels et servers ouvertes, et .panels, le chemin du nœud sous le curseur, en bas](shots/data-tree.svg)

| Touche | Effet |
|---|---|
| `F7` | Rechercher dans les clés et les valeurs ; `Shift+F7` recherche à nouveau |
| `Ctrl+S` | Trouver une clé au fur et à mesure de la saisie |
| `Ctrl+Ins` | Copier le chemin du nœud dans le presse-papiers |
| `Ctrl+Shift+C` | Copier la valeur du nœud dans le presse-papiers |
| `Shift+F4` | Modifier le fichier |
| `Esc` | Fermer la fenêtre |

Le menu *Données* contient les mêmes commandes, plus *Tout déplier*.

## Recherche dans un tableau

`F7` dans le tableau recherche un texte dans les enregistrements. `Shift+F7` répète la recherche.

- *Texte cherché* est le texte à chercher.
- *Respecter la casse* distingue les majuscules des minuscules.
- *Portée* : *Dans le champ courant* ne cherche que dans la colonne où se trouve le curseur, *Tous les champs* dans
  toutes les colonnes.
- *Direction* : *En avant* du curseur vers le dernier enregistrement, *En arrière* vers le premier, ou *Du début* à
  partir du premier enregistrement.

## Tableaux

Un fichier dBase, SQLite ou CSV s'ouvre en tableau d'enregistrements.

![Un fichier CSV en tableau : une ligne d'en-tête de cinq colonnes et huit enregistrements, et 1/8 sur le cadre du bas](shots/table-view.svg)

- `F2` affiche la structure du tableau : ses champs et leurs types.
- `F3` sur un champ mémo affiche le texte du mémo dans une boîte, où les touches de la visionneuse fonctionnent.
- `F6` sur un fichier SQLite demande une requête. Seule une requête de lecture est exécutée ; le fichier n'est
  jamais modifié.
- `Shift+F6` sur un fichier CSV ou TSV règle la façon dont il est découpé en cellules : le *Séparateur* (*Virgule*,
  *Point-virgule*, *Tabulation*, *Barre verticale*, ou *Autre* avec le caractère tapé à côté), si la première ligne
  est un en-tête (*Première ligne = en-tête*), et l'*Encodage*.
