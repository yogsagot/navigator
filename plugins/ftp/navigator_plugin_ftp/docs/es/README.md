# FTP

El complemento FTP abre en un panel los archivos de un servidor FTP o FTPS: puede explorarlos, ver y editar archivos, y copiarlos hacia dentro y hacia fuera con `F5`. No necesita instalar nada: FTP forma parte de Python.

## Abrir un servidor

`Utilidades > Conexión > FTP...` (o *FTP* bajo *Conexión* en el cuadro de `Alt+F1`/`Alt+F2`) abre un gestor de conexiones como el de los demás protocolos (la página *Conexiones* de la Ayuda), con una línea más:

- *Cifrar con TLS (FTPS)*: marcada, la sesión y los datos viajan por TLS (`ftps://`); sin marcar, FTP sin cifrar
  (`ftp://`). Una conexión nueva empieza sin marcar.

Si *Usuario* se deja vacío, se inicia sesión como anónimo. La contraseña se pide cuando el servidor la quiere, y puede guardarse en el llavero del escritorio.

Desde la línea de órdenes: `nav ftp://user@host/dir` o `nav ftps://host/`.

## Qué funciona

Listar, ver, editar, copiar hacia dentro y hacia fuera, crear directorios, renombrar, borrar y cambiar permisos funcionan como en el disco. Un servidor que lista sus archivos con `MLSD` da sus horas exactas; el `LIST` de uno más antiguo se lee lo mejor que se puede. Una conexión que el servidor corta se vuelve a establecer.
