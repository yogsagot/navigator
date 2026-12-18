# Fotos

El complemento photos muestra en los paneles lo que dice el EXIF de una imagen, renombra las imágenes según cuándo se tomaron y transforma muchas imágenes a la vez. Necesita Pillow, la biblioteca de imágenes de Python (`pip install Pillow`); sin ella, las órdenes aparecen en gris y lo indican.

## En los paneles

El cuadro *Configurar columnas* (`Alt+K`) tiene tres columnas para la vista detallada, desactivadas al principio:

| Columna | Qué muestra |
|---|---|
| *Tomada* | Cuándo se tomó la imagen, tal como lo registró la cámara |
| *Cámara* | La marca y el modelo de la cámara |
| *Píxeles* | Su anchura y altura, tal como se ve (una imagen que la cámara registró como girada se muestra girada) |

`Alt+B` (orden) tiene *por fecha de toma*: las imágenes desde la más antigua, y luego los archivos que no dicen cuándo se tomaron.

Las imágenes solo se leen mientras se muestra una de estas columnas o el panel está ordenado por fecha de toma, así que el complemento no cuesta nada en un directorio donde no las usa. Se leen imágenes JPEG, TIFF, PNG, WebP y (con los plugins de Pillow para ellas) HEIC y AVIF.

## Renombrar por fecha de toma

Seleccione las imágenes y elija `Utilidades > Complementos > Fotos (EXIF) > Renombrar por fecha de toma...`, o la misma entrada en el menú contextual de una imagen (bajo *Complementos*). Abre el cuadro de renombrado múltiple (`Alt+A`) con la fecha de toma de cada imagen como su hora y la máscara de nombre `[Y]-[M]-[D]_[h][m][s]`, así que `IMG_4021.jpg` pasa a ser `2026-07-14_183302.jpg`. Todo lo que hace el cuadro está disponible: cambie la máscara (`[Y][M][D]_[C:3]`, `[N]_[Y]`...), vea cada nombre nuevo antes de que se renombre nada y deshaga el renombrado con `Ctrl+Z`. Una imagen que no dice cuándo se tomó usa la hora de su archivo.

La máscara con la que empezó aquí no se guarda como la propia del cuadro: el siguiente `Alt+A` parte de lo que usó allí por última vez.

## Transformar imágenes

Seleccione las imágenes y elija `Utilidades > Complementos > Fotos (EXIF) > Transformar imágenes...`:

| Opción | Qué hace |
|---|---|
| *Enderezar* | Gira cada imagen según cómo registró la cámara que se sostenía, para que se vea derecha en todas partes |
| *Reducir* | Encoge una imagen cuyo lado más largo supera el número de píxeles indicado; una más pequeña se deja como está |
| *Quitar metadatos* | Omite el EXIF (cámara, ajustes, el lugar donde se tomó) y el perfil de color. Hágalo antes de compartir imágenes |
| *Conservar fechas de archivo* | Los archivos nuevos conservan las fechas de modificación de los originales |
| *Formato de archivo* | Guarda como JPEG, PNG, WebP o TIFF, o cada una en su propio formato |
| *Calidad* | Para JPEG y WebP: 95 apenas se distingue del original; un valor menor da un archivo más pequeño |
| *Escribir* | Sobre los originales, o como archivos nuevos cuyo nombre lleva añadido el sufijo (`photo_edited.jpg`) |

Volver a guardar un JPEG pierde un poco de calidad cada vez, se elija lo que se elija. Convertir a otro formato escribe un archivo nuevo (`photo.png`) y deja el original. Cada imagen se escribe entera o no se escribe: una que falla se lista al final, y las demás se completan.
