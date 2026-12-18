# Música

El complemento music lee las etiquetas de sus canciones (MP3, FLAC, Ogg, Opus, M4A y otras), las muestra en los paneles, renombra las canciones según ellas y las edita.

## En los paneles

El cuadro *Configurar columnas* (`Alt+K`) tiene, para la vista detallada, *Artista*, *Álbum*, *Título*, *Pista* (`3/12`) y *Duración* (`3:45`), todas desactivadas al principio. `Alt+B` (orden) tiene *por álbum y pista*: por artista del álbum, álbum, disco y pista, en el orden en que suena un álbum.

Las canciones solo se leen mientras se muestra una de estas columnas o el panel está ordenado por álbum, así que un directorio donde no las usa no cuesta nada.

## Renombrar por etiquetas

Marque canciones y elija `Utilidades > Complementos > Etiquetas de música > Renombrar por etiquetas...` (también en `Archivo > Herramientas de renombrado`). Abre el cuadro de renombrado múltiple (`Alt+A`) con las etiquetas de cada canción como campos de la máscara de nombre, empezando por `[F:track] - [F:title]`: `track01.mp3` pasa a ser `01 - Hells Bells.mp3`. Cambie la máscara a su gusto:

| Campo | Qué pone |
|---|---|
| `[F:artist]`, `[F:albumartist]` | El artista, el artista del álbum |
| `[F:album]`, `[F:title]`, `[F:genre]` | El álbum, el título de la canción, su género |
| `[F:track]`, `[F:disc]` | El número de pista, con dos cifras (`03`); el número de disco |
| `[F:year]` | El año |

Una `/` en una etiqueta (`AC/DC`) se convierte en `_`, y una canción sin una etiqueta deja ese campo vacío. Todo lo que hace el cuadro está disponible: la vista previa de cada nombre nuevo, las comprobaciones y `Ctrl+Z`.

## Editar etiquetas

`Utilidades > Complementos > Etiquetas de música > Editar etiquetas...`, o *Música: editar etiquetas...* en el menú contextual de una canción (bajo *Complementos*), muestra el título, el artista, el álbum, el artista del álbum, el año, la pista, el disco y el género. Con varias canciones marcadas, un campo muestra lo que todas tienen en común y queda vacío donde difieren: solo se escriben los campos que usted cambia, en cada canción marcada. Vaciar un campo que todas tenían elimina esa etiqueta.

Las canciones se escriben en un hilo aparte, con un cuadro de progreso cuando son muchas. `Archivo > Deshacer` (`Ctrl+Z`) devuelve las etiquetas anteriores.

El complemento necesita el paquete de Python `mutagen`; sin él, las órdenes aparecen en gris y lo indican.
