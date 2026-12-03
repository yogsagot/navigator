# Conexiones

Cómo se pone un panel en un servidor, y cómo se guardan las conexiones que usa. Qué es cada tipo de lugar, y las
otras formas de llegar a uno, se explican en [Lugares distintos del disco](drives.md).

## El gestor de conexiones

Cada elemento de *Utilidades > Conexión*, como *SSH (SFTP)* (`Alt+F11`), abre a la izquierda las conexiones
guardadas para ese protocolo y a la derecha las líneas de una conexión.

![El cuadro de conexión SSH: tres conexiones guardadas a la izquierda, y el nombre, servidor, usuario, puerto y directorio de la primera a la derecha](shots/link-manager.svg)

- El cuadro se abre con las líneas vacías. Rellénelas y pulse *Conectar* para una conexión que no se guarda.
- Elija una conexión en *Guardadas* para ponerla en las líneas. Un doble clic conecta con ella.
- *Nueva* crea una conexión guardada, con un nombre que puede sobrescribir. *Guardar* conserva lo que cambió; una
  conexión cambiada se señala con `*`, y al dejarla se pregunta si se debe guardar. *Eliminar* quita la conexión.
- *Conectar* lleva allí el panel activo. Desde *Utilidades > Shell remoto* abre en cambio un shell en una ventana.

Las líneas son las de [una conexión](#una-conexión). Cada una recuerda lo que contenía antes; `Down` en una línea
abre su historial.

El gestor SSH tiene tres más:

- *Opciones ssh* se pasan a `ssh` cuando se abre un shell remoto.
- *Redirecciones* ajusta las [redirecciones de puertos](#redirecciones-de-puertos) de la conexión.
- *Copiar clave* pone una de sus claves públicas en el servidor, para que las conexiones posteriores no necesiten
  contraseña.

*Configurar* del gestor de rclone ejecuta `rclone config` para configurar los remotos.

## Una conexión

![El cuadro de conexión SSH relleno: servidor, usuario, puerto, directorio y nombre, y Guardar en la lista de conexiones](shots/connect.svg)

| Línea | Lo que es |
|---|---|
| *Servidor* | El nombre o la dirección del servidor. Para SSH sirve un nombre `Host` de `~/.ssh/config`, y lo que dice el archivo rellena el usuario y el puerto que se dejen vacíos |
| *Usuario* | El usuario con el que conectar |
| *Puerto* | El puerto, cuando no es el habitual del protocolo |
| *Directorio* | Dónde empieza el panel en el servidor |
| *Nombre* | El nombre con el que se guarda la conexión |

Las líneas varían un poco entre protocolos: una conexión FTP tiene *Cifrar con TLS*, que la convierte en FTPS, y un
lugar GVfs/KIO solo tiene un *Nombre* y un *URI*.

*Guardar en la lista de conexiones* guarda la conexión con su nombre, para volver a conectar en un paso.

## Contraseñas y frases de paso

La contraseña de un servidor, o la frase de paso de una clave privada, se pide cuando la conexión la necesita.
*Guardar en el llavero* la recuerda en el llavero del escritorio, para que no se vuelva a pedir. Solo se muestra
donde hay un llavero en el que guardarla.

## Una clave de servidor desconocida

La primera vez que se conecta a un servidor SSH, su clave de servidor no está en `~/.ssh/known_hosts`, y se le
pregunta si desea continuar, igual que pregunta `ssh`.

![La pregunta Servidor SSH desconocido: el servidor, el tipo y la huella de su clave, y los botones Aceptar, Guardar y Cancelar](shots/host-key.svg)

- *Aceptar* confía en la clave solo para esta conexión.
- *Guardar* además la escribe en `~/.ssh/known_hosts`, para que no se le vuelva a preguntar.
- *Cancelar* no conecta.

Antes de aceptar, compare la huella que se muestra con una que haya obtenido del administrador del servidor.

## Redirecciones de puertos

*Redirecciones* en el gestor SSH lista las redirecciones de puertos de una conexión. *Añadir*, *Editar* y
*Eliminar* cambian la lista, que se guarda con la conexión cuando la guarda.

![El cuadro Redirecciones de puertos: dos redirecciones locales, una remota y una dinámica SOCKS, con Añadir, Editar y Eliminar](shots/port-forwards.svg)

| Tipo | Lo que hace |
|---|---|
| *Local (-L)* | Un puerto de esta máquina lleva al destino, alcanzado desde el servidor |
| *Remota (-R)* | Un puerto del servidor lleva al destino, alcanzado desde esta máquina |
| *Dinámica, SOCKS (-D)* | Un puerto de esta máquina es un proxy SOCKS a través del servidor |

*Dirección escucha* y *Puerto de escucha* son el extremo que espera las conexiones, y *Servidor de destino* y
*Puerto de destino* adonde se envían. Una redirección dinámica no tiene destino.

## Conexiones guardadas

*Utilidades > Conexiones guardadas* lista en un solo cuadro las conexiones guardadas de todos los protocolos.
*Conectar* abre la que está bajo el cursor, *Editar* la cambia, *Añadir* crea una nueva y *Eliminar* la quita. Los
cambios se conservan cuando sale con *Aceptar*.

![El cuadro Conexiones guardadas: cinco conexiones por SFTP, FTP, SMB y S3, cada una con su nombre, protocolo y servidor](shots/saved-links.svg)

*Utilidades > Desconectar*, `Alt+H`, cierra una conexión; un panel que la mostraba vuelve al disco.
