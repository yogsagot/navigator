# Cliente API

![Una petición en el cliente API: el método y la URL, el entorno, las páginas de la petición y el JSON que devolvió](shots/api-request.svg)

El cliente API envía peticiones HTTP y muestra lo que vuelve, como hacen Postman y Bruno. Guarda las peticiones como
lo hace Bruno: una **colección** es una carpeta con un archivo `bruno.json`, y cada petición es en ella un archivo
de texto `.bru`, así que una colección se puede recorrer en un panel, guardar en git y abrir también en Bruno.

`Enter` sobre un archivo `.bru` abre la petición en su ventana. *Utilidades > Complementos > Cliente API* tiene el
resto:

| Entrada | Qué hace |
|---|---|
| *Nueva petición...* | Una petición en el directorio del panel, con el nombre que se da en un cuadro. Un directorio que no está en ninguna colección se convierte en una |
| *Importar cURL...* | Una orden `curl`, pegada, abierta como petición nueva |
| *Importar Postman...* | Una colección de Postman (v2.1) convertida en colección en una carpeta nueva del directorio del panel |
| *Importar OpenAPI...* | Un documento OpenAPI 3 (JSON o YAML) convertido en colección: una petición por operación, una carpeta por etiqueta, un entorno por servidor |
| *Entornos...* | Los entornos de la colección en la que está el panel |
| *Historial...* | Lo enviado, lo más reciente primero |

## La ventana de petición

La línea superior tiene el método, la URL y *Enviar*; la de debajo, el **entorno** del que se rellenan las
`{{variables}}` de la petición. Debajo están las páginas de la petición:

- *Parámetros*: la consulta (query). Sigue a la URL, y la URL la sigue a ella.
- *Cabeceras*: las cabeceras propias de la petición. Las de sus carpetas y de la colección (`folder.bru`,
  `collection.bru`) se añaden al enviarla, y ganan las de la propia petición.
- *Cuerpo*: su tipo -- ninguno, JSON, texto, XML, un formulario codificado como URL o un formulario multipart -- y
  su texto, en el editor, o sus campos. Un campo multipart cuyo valor es `@file(path)` envía ese archivo.
- *Autenticación*: ninguna, *inherit* (la de la carpeta o la de la colección), Basic, Bearer, una clave de API en
  una cabecera o en la consulta, o las client credentials de OAuth2, cuyo token se obtiene una vez y se guarda
  hasta que caduca.
- *Variables*: las variables propias de la petición.

En una página de líneas, `Ins` añade una, `Enter` la edita, `Del` la borra y `Space` la cambia entre enviada y
guardada pero no enviada, como hacen los botones junto a la lista.

Debajo de las páginas está lo que volvió: el estado, el tiempo que tardó y el tamaño, luego el cuerpo -- el JSON
sangrado y coloreado, Markdown y HTML mostrados como los muestra `F3` -- y las cabeceras. Una variable que nada
define se nombra junto al entorno y se envía tal como está escrita.

| Tecla | Qué hace |
|---|---|
| `Ctrl+Enter` | Envía la petición. *Petición > Detener* la detiene |
| `F2` | Guarda la petición en su archivo `.bru`. Una petición nunca guardada pide un nombre |
| `F3` | El cuerpo de la respuesta en una ventana de visor |
| `Shift+F3` | Un cuerpo JSON como el árbol de datos de `F3` |
| `Shift+F2` | Guarda el cuerpo de la respuesta en un archivo |

*Petición > Copiar como cURL* pone la petición en el portapapeles como una orden `curl`, con sus variables
rellenadas y su autenticación añadida. Al guardar se conserva lo que la ventana no muestra: una colección creada en
Bruno mantiene sus scripts y pruebas, que el cliente API no ejecuta.

## Variables y entornos

`{{name}}` en la URL, una cabecera, un campo o el cuerpo se rellena al enviar la petición, con el primero de estos
lugares que lo define: las variables propias de la petición, las de sus carpetas (la más cercana primero), el
entorno elegido y, por último, las de la propia colección. `{{process.env.NAME}}` lee el archivo `.env` junto a
`bruno.json` y después el entorno propio de Navigator.

*Entornos...* lista los entornos de la colección (`environments/NAME.bru`) y las variables de cada uno. Una variable
marcada como *Secreto* guarda su valor en el llavero del escritorio, nunca en el archivo: el archivo solo la
nombra, así que una colección se puede compartir sin sus contraseñas ni tokens. Sin llavero, escribe el valor de un
secreto en el archivo `.env` con el mismo nombre.

## Historial

Cada petición enviada se guarda con lo que recibió. *Historial...* las lista; el filtro deja las líneas que
contienen lo que se escribe en él. `Enter` abre una petición tal como se envió, sin guardar, con su respuesta a la
vista; `F3` muestra la respuesta; `Del` borra la entrada. *Borrar historial*, en la página *Inicio* de *Opciones >
Ajustes*, lo vacía en cada inicio, como hace con los historiales propios de Navigator.

## En los paneles

La columna *Método*, marcada en *Configurar columnas*, muestra el método de cada petición junto a su nombre. Un clic
derecho sobre un archivo `.bru` ofrece *Abrir en el cliente API* y *Copiar como cURL*, la petición tal como está
escrita.

## Ajustes

*Opciones > Ajustes > Cliente API* tiene el tiempo de espera, si se siguen las redirecciones y se comprueban los
certificados, el cuerpo de respuesta más grande que se lee, cuántas peticiones guarda el historial y si `Enter`
sobre un archivo `.bru` lo abre aquí. El complemento necesita `httpx`; sin él no se envía nada, y la ventana de
petición dice qué instalar.
