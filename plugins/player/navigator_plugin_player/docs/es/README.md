# Reproductor

El complemento player reproduce música en segundo plano mientras usted trabaja: seleccione canciones o directorios
enteros en un panel y reprodúzcalos, y una pequeña ventana muestra la cola. Usa [mpv](https://mpv.io), que debe estar
instalado (paquete `mpv`); sin él, las órdenes aparecen en gris y lo indican.

## Reproducir

`Utilidades > Complementos > Cola de reproducción`, o el menú contextual (bajo *Complementos*) de un archivo de sonido o
de un directorio:

| Comando | Qué hace |
|---|---|
| *Reproducir selección* | Reproduce los archivos seleccionados (o el que está bajo el cursor) ahora, en lugar de lo que había en la cola |
| *Añadir a la cola* | Los añade detrás de lo que hay en la cola; los reproduce si no suena nada |
| *Mostrar reproductor* | Abre la ventana de la cola |
| *Detener* | Detiene la reproducción y vacía la cola |

Un directorio se reproduce entero, con todo lo que contiene. Las listas de reproducción (`.m3u`, `.pls`, `.cue`) se
reproducen como la lista que son.

## El reproductor

La ventana muestra lo que suena, cuánto lleva, el volumen y la cola (`▶` marca la pista que suena). Al cerrarla, la
música sigue sonando; *Mostrar reproductor* la vuelve a abrir. Sus teclas:

| Tecla | Qué hace |
|---|---|
| `Space` | Pausa, o reanuda la reproducción |
| `Enter` | Reproduce la pista bajo el cursor |
| `Ctrl+Right` / `Ctrl+Left` | Pista siguiente / anterior |
| `Right` / `Left` | Avanza / retrocede (5 segundos) |
| `Gray +` / `Gray -` | Sube / baja el volumen |
| `Ins` | Añade la selección del panel a la cola |
| `Del` | Quita de la cola la pista bajo el cursor |

Las mismas están en el menú *Reproductor* de la ventana, y pueden reasignarse en
`Opciones > Configuración > Asignación de teclas`.

## Al salir de Navigator

La música se detiene. Con `stop_on_exit` desactivado sigue sonando, y el siguiente Navigator retoma la misma cola.

## Ajustes

En `navigator.ini`, en `[plugin_player]`:

| Ajuste | Qué hace |
|---|---|
| `enter_plays` | `Enter` sobre un archivo de sonido lo reproduce, en lugar de lo que diga `extensions.ini` (desactivado al principio) |
| `stop_on_exit` | La música se detiene al salir de Navigator (activado al principio) |
| `mpv_options` | Con qué se inicia mpv (`--no-video` al principio: solo sonido) |
| `seek_seconds` | Cuánto avanzan o retroceden `Left` y `Right` (5) |
