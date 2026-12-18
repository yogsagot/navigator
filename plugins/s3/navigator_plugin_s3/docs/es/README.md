# Amazon S3

El complemento S3 abre buckets en un panel: en Amazon S3 o en cualquier servicio que hable su protocolo, como MinIO, Ceph, Cloudflare R2, Backblaze B2, Wasabi o DigitalOcean Spaces. Puede explorarlos, ver y editar archivos, y copiar archivos hacia dentro y hacia fuera con `F5`. Necesita el paquete de Python `boto3`, que se instala junto con el complemento.

## Abrir un bucket

`Utilidades > Conexión > S3 (Amazon S3)...` (o *S3* bajo *Conexión* en el cuadro de `Alt+F1`/`Alt+F2`) abre un gestor de conexiones como el de los demás protocolos (la página *Conexiones* de la Ayuda), con estas líneas:

| Línea | Qué es |
|---|---|
| *Endpoint* | La dirección del servicio. Una conexión nueva empieza con la de Amazon, `s3.amazonaws.com`; también sirve una regional, como `s3.eu-west-1.amazonaws.com`. Cualquier otra dirección, como `minio.lan:9000`, es un servicio aparte |
| *Clave de acceso* | Quién es usted. Vacía, usa las credenciales de AWS ya configuradas (el entorno, `~/.aws`, el rol de una instancia); el nombre de un perfil de `~/.aws` usa ese perfil; cualquier otra cosa es un ID de clave de acceso, y su clave secreta se pide como contraseña |
| *Bucket/carpeta* | El bucket, y un directorio dentro de él, donde empieza el panel. Vacío, lista los buckets |
| *Cifrar con TLS (HTTPS)* | Marcada, se llega al servicio por HTTPS (`s3://`); sin marcar, por HTTP sin cifrar (`s3+http://`), como suele ocurrir con un MinIO en la máquina de al lado |

La clave secreta puede guardarse en el llavero del escritorio cuando se pide; nunca se escribe en ningún otro sitio.

Desde la línea de órdenes: `nav s3://s3.amazonaws.com/bucket/dir` o `nav s3+http://KEY@minio.lan:9000/bucket`.

## Qué se muestra

La raíz lista los buckets de la cuenta. Una clave que no tiene permiso para listarlos puede abrir igualmente un bucket por su nombre. Dentro de un bucket, los directorios son los prefijos de los objetos hasta una `/`.

- Un archivo se sube entero cuando se copia hacia dentro: uno grande sube por partes a medida que se lee.
- Renombrar un archivo lo copia en el servidor y borra el original. Un directorio se copia y después se borra.
- Los objetos no tienen permisos, propietarios ni enlaces que establecer, y su hora es la de su subida.

## Cuando falla

Un endpoint al que no se puede llegar cierra la conexión, y el panel vuelve al disco. Una clave secreta incorrecta se vuelve a pedir. Sin ninguna credencial, Navigator le indica que dé una clave de acceso o que configure una en `~/.aws`.
