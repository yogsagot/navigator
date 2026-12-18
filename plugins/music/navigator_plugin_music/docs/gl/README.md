# Música

O complemento music le as etiquetas das súas cancións (MP3, FLAC, Ogg, Opus, M4A e outros formatos), móstraas nos
paneis, renomea as cancións segundo elas e permite editalas.

## Nos paneis

O cadro *Configurar columnas* (`Alt+K`) ten, para a vista detallada, *Artista*, *Álbum*, *Título*, *Pista* (`3/12`) e
*Duración* (`3:45`), todas desactivadas ao principio. `Alt+B` (orde) ten *por álbum e pista*: por artista do álbum,
álbum, disco e pista, tal como se reproduce un álbum.

As cancións só se len mentres se mostra unha destas columnas ou o panel está ordenado por álbum, de modo que un
directorio onde non as use non custa nada.

## Renomear por etiquetas

Seleccione cancións e escolla `Utilidades > Complementos > Etiquetas de música > Renomear por etiquetas...` (tamén en
`Ficheiro > Ferramentas de renomeado`). Ábrese o cadro de renomeado múltiple (`Alt+A`) coas etiquetas de cada canción
como campos da máscara de nome, comezando por `[F:track] - [F:title]`: `track01.mp3` pasa a ser
`01 - Hells Bells.mp3`. Cambie a máscara como queira:

| Campo | Que pon |
|---|---|
| `[F:artist]`, `[F:albumartist]` | O artista, o artista do álbum |
| `[F:album]`, `[F:title]`, `[F:genre]` | O álbum, o título da canción, o seu xénero |
| `[F:track]`, `[F:disc]` | O número de pista, con dúas cifras (`03`); o número de disco |
| `[F:year]` | O ano |

Unha `/` nunha etiqueta (`AC/DC`) convértese en `_`, e unha canción sen unha etiqueta deixa ese campo baleiro. Todo o
que fai o cadro está dispoñible: a vista previa de cada nome novo, as comprobacións e `Ctrl+Z`.

## Editar etiquetas

`Utilidades > Complementos > Etiquetas de música > Editar etiquetas...`, ou *Música: editar etiquetas...* no menú do botón
dereito dunha canción (en *Complementos*), mostra o título, o artista, o álbum, o artista do álbum, o ano, a pista, o
disco e o xénero. Con varias cancións seleccionadas, un campo mostra o que teñen todas en común e queda baleiro onde
difiren: só se escriben os campos que cambie, en todas as cancións seleccionadas. Baleirar un campo que tiñan todas
elimina esa etiqueta.

As cancións escríbense nun fío, cun cadro de progreso se son moitas. `Ficheiro > Desfacer` (`Ctrl+Z`) restaura as
etiquetas anteriores.

O complemento necesita o paquete de Python `mutagen`; sen el, as ordes aparecen en gris e indícano.
