# Directorios HTTP

El complemento Directorios HTTP abre en un panel el listado de directorio de un servidor web: las páginas que Apache, nginx, lighttpd, Caddy o `python -m http.server` generan para un directorio, como la réplica de una distribución, las descargas de un servidor de compilación o la carpeta compartida de un compañero. Sus archivos se listan como los de un directorio. `F3` muestra uno, `F5` copia archivos de allí al otro panel, y `Enter` entra en un directorio.

## Abrir uno

- `Utilidades > Conexión > Directorio HTTP...`, o *Directorio HTTP...* bajo *Conexión* en el cuadro de `Alt+F1`/`Alt+F2`: escriba
  la dirección, como `https://mirror.example.org/pub/`.
- En la línea de órdenes, al arrancar: `nav https://mirror.example.org/pub/`.

`Alt+H` (Desconectar) lo cierra, como cualquier conexión.

## Qué se muestra

Los nombres salen de los enlaces de la página: cada enlace a algo de ese directorio es una entrada, y uno que termina en `/` es un directorio. Los enlaces a otros sitios, los enlaces de ordenación de la página y su directorio padre se omiten. La hora y el tamaño son los que muestra la página. Muchos servidores redondean el tamaño (`12K`), así que los tamaños del panel pueden ser aproximados; el tamaño que se usa al ver o copiar es el exacto del servidor.

`F3` lee un archivo grande por partes cuando el servidor lo permite, de modo que un archivo grande se abre enseguida. Si no, el archivo se descarga entero primero. No se puede escribir nada: copiar al panel, borrar, renombrar y crear directorios aparecen en gris.

## Contraseñas

Un servidor que pide contraseña necesita un usuario en la dirección: `https://ann@files.example.org/private/`. Navigator pide entonces la contraseña, y *Guardar en el llavero* la conserva en el llavero del escritorio. Se envía solo a ese servidor, y no se pasa a donde el servidor redirija.

Prefiera direcciones `https://` para todo lo que necesite contraseña: por `http://` la contraseña viaja sin cifrar.
