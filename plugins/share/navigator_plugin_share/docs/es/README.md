# Compartir en la web

El complemento de compartir en la web envía archivos a un teléfono, una tableta u otro ordenador de la misma red, sin cables, sin nube y sin aplicaciones: Navigator ofrece los archivos en una página web temporal, y el otro dispositivo la abre escaneando un código QR.

## Compartir

Seleccione archivos (y directorios) y elija `Utilidades > Complementos > Compartir en la web...`, o *Compartir en la red...* en el menú contextual (bajo *Complementos*). Se abre una ventana con:

- un código QR: escanéelo con la cámara del teléfono para abrir la página;
- la dirección, para escribirla en el navegador de otro ordenador (*Copiar dirección* la pone en el portapapeles);
- cuántas veces se ha descargado algo, en el título y junto a la dirección.

La página lista lo que se comparte: cada archivo para descargar, cada directorio como un zip de su contenido y, si hay más de uno, todo junto en un solo zip. Cierre la ventana, o pulse *Detener*, para terminar de compartir; también termina al salir de Navigator. Puede seguir trabajando en Navigator mientras comparte.

## Lo que conviene saber sobre la seguridad

- La dirección lleva un código aleatorio. Un dispositivo sin él (o con uno incorrecto) recibe *not found*, y nunca se ofrece nada más: solo lo que usted seleccionó, nunca otros archivos del ordenador. Un enlace dentro de un directorio compartido que lleva fuera de él se deja fuera de su zip.
- Se comparte solo en la red local, y solo mientras su ventana está abierta.
- La página es HTTP simple, no HTTPS: cualquiera en la misma red que vea la dirección podría descargar los archivos. Úsela en una red de confianza (la de casa, no el Wi-Fi de una cafetería).
- Un cortafuegos en este ordenador puede impedir el paso a los otros dispositivos: permita el puerto que aparece en la dirección, o fije un puerto (más abajo) y permita ese.

## Recibir archivos

Con `allow_upload` activado, la página también tiene *Send files here* (Enviar archivos aquí): los archivos enviados desde el teléfono llegan al directorio del panel, con sus propios nombres (numerados si el nombre ya está ocupado), cada uno no mayor que el límite. Desactivado al principio.

## Ajustes

En `navigator.ini`, en `[plugin_share]`:

| Ajuste | Qué hace |
|---|---|
| `allow_upload` | La página acepta archivos que se le envían (desactivado al principio) |
| `max_upload_mib` | El archivo más grande que se puede enviar, en MiB (2048) |
| `address` | La dirección en la que se comparte; vacía, la dirección de este ordenador en la red local |
| `port` | El puerto; 0 (al principio), cualquiera libre |

El código QR necesita el paquete de Python `segno`; sin él, la ventana muestra solo la dirección.
