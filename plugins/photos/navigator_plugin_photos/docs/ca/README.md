# Fotos

El connector photos mostra als plafons el que diu l'EXIF d'una imatge, reanomena les imatges segons quan es van fer i transforma moltes imatges alhora. Necessita Pillow, la biblioteca d'imatges de Python (`pip install Pillow`); sense ella les ordres apareixen en gris i ho diuen.

## Als plafons

El quadre *Configuració de columnes* (`Alt+K`) té tres columnes per a la vista detallada, desactivades al principi:

| Columna | Què mostra |
|---|---|
| *Presa* | Quan es va fer la imatge, tal com ho va enregistrar la càmera |
| *Càmera* | La marca i el model de la càmera |
| *Píxels* | L'amplada i l'alçada, tal com es veu (una imatge que la càmera va enregistrar girada es mostra girada) |

`Alt+B` (l'ordre del plafó) té *per data de presa*: les imatges de la més antiga ençà, i després els fitxers que no diuen quan es van fer.

Les imatges només es llegeixen mentre es mostra alguna d'aquestes columnes o el plafó està ordenat per data de presa, de manera que el connector no costa res en un directori on no les feu servir. Es llegeixen imatges JPEG, TIFF, PNG, WebP i (amb els connectors de Pillow per a aquests formats) HEIC i AVIF.

## Reanomenar per data de presa

Marqueu les imatges i trieu `Utilitats > Connectors > Fotos (EXIF) > Reanomena per data de presa...`, o la mateixa entrada al menú contextual d'una imatge (sota *Connectors*). S'obre el quadre de reanomenament múltiple (`Alt+A`) amb la data de presa de cada imatge com a hora i la màscara de nom `[Y]-[M]-[D]_[h][m][s]`, de manera que `IMG_4021.jpg` esdevé `2026-07-14_183302.jpg`. Tot el que fa el quadre hi és: canvieu la màscara (`[Y][M][D]_[C:3]`, `[N]_[Y]`...), vegeu cada nom nou abans que es reanomeni res i desfeu el reanomenament amb `Ctrl+Z`. Una imatge que no diu quan es va fer fa servir l'hora del seu fitxer.

La màscara amb què heu començat aquí no es desa com a pròpia del quadre: el següent `Alt+A` comença pel que hi vau fer servir l'última vegada.

## Transformar imatges

Marqueu les imatges i trieu `Utilitats > Connectors > Fotos (EXIF) > Transforma imatges...`:

| Opció | Què fa |
|---|---|
| *Redreça* | Gira cada imatge segons com la càmera va enregistrar que se subjectava, perquè es vegi dreta a tot arreu |
| *Redueix* | Redueix una imatge el costat més llarg de la qual supera el nombre de píxels indicat; una de més petita es deixa tal com és |
| *Treu les metadades* | Omet l'EXIF (càmera, ajustos, el lloc on es va fer) i el perfil de color. Feu-ho abans de compartir imatges |
| *Conserva les dates dels fitxers* | Els fitxers nous conserven les dates de modificació dels originals |
| *Format de fitxer* | Desa com a JPEG, PNG, WebP o TIFF, o cada una en el seu format |
| *Qualitat* | Per a JPEG i WebP: 95 gairebé no es distingeix de l'original; un valor més baix fa el fitxer més petit |
| *Escriu* | Sobre els originals, o com a fitxers nous amb el sufix afegit al nom (`photo_edited.jpg`) |

Desar de nou un JPEG perd una mica de qualitat cada vegada, triï el que triï. Convertir a un altre format escriu un fitxer nou (`photo.png`) i deixa l'original. Cada imatge s'escriu sencera o no s'escriu gens: la que falla es llista al final, i les altres es completen.
