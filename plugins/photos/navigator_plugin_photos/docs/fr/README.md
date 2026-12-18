# Photos

Le plugin photos affiche dans les panneaux ce que dit l'EXIF d'une image, renomme les images d'après le moment de la prise de vue et transforme de nombreuses images à la fois. Il a besoin de Pillow, la bibliothèque d'images de Python (`pip install Pillow`) ; sans elle, les commandes sont grisées et le disent.

## Dans les panneaux

La boîte *Réglage des colonnes* (`Alt+K`) propose trois colonnes pour la vue détaillée, désactivées au départ :

| Colonne | Ce qu'elle affiche |
|---|---|
| *Prise* | Quand l'image a été prise, tel que l'appareil l'a enregistré |
| *Appareil* | La marque et le modèle de l'appareil |
| *Pixels* | Sa largeur et sa hauteur, telles qu'on la voit (une image que l'appareil a enregistrée comme tournée est affichée tournée) |

`Alt+B` (ordre de tri) propose *par date de prise de vue* : les images de la plus ancienne à la plus récente, puis les fichiers qui ne disent pas quand ils ont été pris.

Les images ne sont lues que tant que l'une de ces colonnes est affichée, ou que le panneau est trié par date de prise de vue : le plugin ne coûte donc rien dans un répertoire où vous ne les utilisez pas. Les images JPEG, TIFF, PNG, WebP et (avec les plugins de Pillow correspondants) HEIC et AVIF sont lues.

## Renommer par date de prise de vue

Sélectionnez les images et choisissez `Utilitaires > Plugins > Photos (EXIF) > Renommer par date de prise de vue...`, ou la même entrée dans le menu contextuel d'une image (sous *Plugins*). Cela ouvre la fenêtre de renommage multiple (`Alt+A`) avec la date de prise de vue de chaque image comme heure et le masque de nom `[Y]-[M]-[D]_[h][m][s]` : `IMG_4021.jpg` devient ainsi `2026-07-14_183302.jpg`. Tout ce que fait la fenêtre est là : modifiez le masque (`[Y][M][D]_[C:3]`, `[N]_[Y]`...), voyez chaque nouveau nom avant que quoi que ce soit ne soit renommé, et annulez le renommage avec `Ctrl+Z`. Une image qui ne dit pas quand elle a été prise utilise la date de son fichier.

Le masque avec lequel vous avez commencé ici n'est pas conservé comme celui de la fenêtre : le prochain `Alt+A` repart de ce que vous y avez utilisé en dernier.

## Transformer des images

Sélectionnez les images et choisissez `Utilitaires > Plugins > Photos (EXIF) > Transformer des images...` :

| Choix | Ce qu'il fait |
|---|---|
| *Tourner droit* | Tourne chaque image selon la façon dont l'appareil a enregistré qu'il était tenu, pour qu'elle s'affiche à l'endroit partout |
| *Réduire* | Rétrécit une image dont le plus grand côté dépasse le nombre de pixels indiqué ; une plus petite est laissée telle quelle |
| *Supprimer les métadonnées* | Retire l'EXIF (appareil, réglages, le lieu de la prise de vue) et le profil couleur. À faire avant de partager des images |
| *Conserver les dates des fichiers* | Les nouveaux fichiers gardent les dates de modification des originaux |
| *Format de fichier* | Enregistre en JPEG, PNG, WebP ou TIFF, ou chacune dans son propre format |
| *Qualité* | Pour JPEG et WebP : 95 se distingue à peine de l'original, une valeur plus basse donne un fichier plus petit |
| *Écrire* | Par-dessus les originaux, ou dans de nouveaux fichiers dont le nom reçoit le suffixe (`photo_edited.jpg`) |

Réenregistrer un JPEG fait perdre un peu de qualité à chaque fois, quel que soit le choix. Convertir vers un autre format écrit un nouveau fichier (`photo.png`) et laisse l'original. Chaque image est écrite en entier ou pas du tout : celle qui échoue est signalée à la fin, et les autres sont traitées.
