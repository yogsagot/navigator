# Fotos

O complemento photos mostra nos paneis o que di o EXIF dunha imaxe, renomea as imaxes segundo cando se tomaron e
transforma moitas imaxes dunha vez. Necesita Pillow, a biblioteca de imaxes de Python (`pip install Pillow`); sen
ela, as ordes aparecen en gris e indícano.

## Nos paneis

O cadro *Configurar columnas* (`Alt+K`) ten tres columnas para a vista detallada, desactivadas ao principio:

| Columna | Que mostra |
|---|---|
| *Tomada* | Cando se tomou a imaxe, tal como o rexistrou a cámara |
| *Cámara* | A marca e o modelo da cámara |
| *Píxeles* | A súa largura e altura, tal como se ve (unha imaxe que a cámara rexistrou como xirada móstrase xirada) |

`Alt+B` (orde) ten *por data de toma*: as imaxes desde a máis antiga e despois os ficheiros que non din cando se
tomaron.

As imaxes só se len mentres se mostra unha destas columnas ou o panel está ordenado por data de toma, de modo que o
complemento non custa nada nun directorio onde non as use. Lense imaxes JPEG, TIFF, PNG, WebP e (cos complementos de
Pillow para eles) HEIC e AVIF.

## Renomear por data de toma

Seleccione as imaxes e escolla `Utilidades > Complementos > Fotos (EXIF) > Renomear por data de toma...`, ou a mesma
entrada no menú do botón dereito dunha imaxe (en *Complementos*). Ábrese o cadro de renomeado múltiple (`Alt+A`) coa
data de toma de cada imaxe como a súa hora e a máscara de nome `[Y]-[M]-[D]_[h][m][s]`, de modo que `IMG_4021.jpg`
pasa a ser `2026-07-14_183302.jpg`. Todo o que fai o cadro está dispoñible: cambiar a máscara (`[Y][M][D]_[C:3]`,
`[N]_[Y]`...), ver cada nome novo antes de renomear nada e desfacer o renomeado con `Ctrl+Z`. Unha imaxe que non di
cando se tomou usa a hora do seu ficheiro.

A máscara coa que empezou aquí non se garda como a propia do cadro: o seguinte `Alt+A` parte do que usou alí por
última vez.

## Transformar imaxes

Seleccione as imaxes e escolla `Utilidades > Complementos > Fotos (EXIF) > Transformar imaxes...`:

| Opción | Que fai |
|---|---|
| *Endereitar* | Xira cada imaxe tal como a cámara rexistrou que se suxeitaba, para que se vexa ben orientada en todas partes |
| *Reducir* | Encolle unha imaxe cuxo lado máis longo supera o número de píxeles indicado; unha máis pequena queda como está |
| *Quitar metadatos* | Omite o EXIF (cámara, axustes, o lugar onde se tomou) e o perfil de cor. Fágao antes de compartir imaxes |
| *Conservar datas dos ficheiros* | Os ficheiros novos conservan as datas de modificación dos orixinais |
| *Formato de ficheiro* | Garda como JPEG, PNG, WebP ou TIFF, ou cada unha no seu propio formato |
| *Calidade* | Para JPEG e WebP: 95 apenas se distingue do orixinal; un valor menor dá un ficheiro máis pequeno |
| *Escribir* | Sobre os orixinais, ou como ficheiros novos a cuxo nome se engade o sufixo (`photo_edited.jpg`) |

Gardar de novo un JPEG perde un pouco de calidade cada vez, escolla o que escolla. Converter a outro formato escribe
un ficheiro novo (`photo.png`) e deixa o orixinal. Cada imaxe escríbese enteira ou non se escribe: a que falla
aparece na lista ao final, e as demais complétanse.
