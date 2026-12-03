# Operaciones con archivos

Copiar, mover, enlazar, dividir y codificar actúan sobre la selección: los archivos marcados del panel activo, o el
archivo bajo el cursor cuando no hay nada marcado. La mayoría se abren con el directorio del otro panel como lugar
donde dejar el resultado.

## Copiar y mover

`F5` copia la selección y `F6` la renombra o la mueve. Ambas abren el mismo cuadro: una línea que dice adónde, los
modos de copia y cuatro opciones.

![El cuadro Copiar: adónde copiar, qué hacer con los archivos que ya están allí y cuatro opciones](shots/copy.svg)

### Adónde

Lo que escriba en la línea decide lo que ocurre:

| Lo que escribe | Lo que significa |
|---|---|
| Un directorio que existe, o un nombre que termina en `/` | Los archivos van a ese directorio |
| Un nombre con `*` o `?` | Cada archivo se renombra según esa máscara, allí adonde va |
| Cualquier otro nombre, con un archivo seleccionado | El nuevo nombre del archivo |
| Cualquier otro nombre, con varios archivos seleccionados | Un directorio que se crea y en el que se copia |

Una máscara se aplica al nombre y a la extensión por separado: `*.bak` da a cada archivo la extensión `bak`. Una
máscara sin punto abarca el nombre entero, de modo que `*` deja cada nombre como está.

`F10`, o el botón *Árbol*, elige el directorio en un árbol. `Down` en la línea abre el historial de los lugares a
los que copió antes.

### Qué hacer con los archivos que ya están allí

| Modo | Lo que hace |
|---|---|
| *Sobrescribir todos los existentes* | Los reemplaza sin preguntar |
| *Añadir a todos los existentes* | Añade cada archivo al final del que ya está allí |
| *Preguntar antes de sobrescribir* | Pregunta por cada uno. La respuesta puede valer para todos los demás |
| *Omitir todos los existentes* | Los deja como están y copia los demás |
| *Actualizar los viejos* | Reemplaza un archivo solo cuando el que se copia es más reciente |

Cuando pregunta, *Renombrar* le permite dar otro nombre a la copia.

### Opciones

- *Comprobar espacio libre* se detiene antes de copiar cuando el destino tiene poco espacio.
- *Conservar atributos* mantiene en las copias los permisos, el propietario y las fechas. Se informa de lo que no
  se pudo mantener; la copia en sí se realiza igualmente.
- *Seguir enlaces* copia aquello a lo que apunta un enlace, no el enlace mismo.
- *Eliminar origen* borra los originales una vez copiados, lo que convierte la copia en un traslado.

El modo y las opciones se recuerdan hasta que sale de Navigator.

### Mientras se ejecuta

El cuadro de progreso muestra la velocidad y el tiempo restante. *Segundo plano* aparta la copia para que pueda
seguir trabajando: aparece un porcentaje en la barra de menús, y un clic sobre él vuelve a mostrar el cuadro. Si la
copia tiene una pregunta mientras está en segundo plano, el porcentaje muestra un `?` y le espera. *Detener*
pregunta antes de abandonar la copia.

Los archivos copiados pierden la marca; los omitidos la conservan.

`Ctrl+Z` deshace la copia; vea [Deshacer](#deshacer).

## Crear un directorio

`F7` crea un directorio en el panel activo. Escriba una ruta como `a/b/c` para crear todos los directorios del
camino, o varios nombres separados por `;` para crear varios.

![El cuadro Crear directorio, con una línea para el nombre](shots/make-directory.svg)

## Renombrado rápido

`Shift+F6`, o *Archivo > Herramientas de renombrado > Renombrado rápido*, pide en un cuadro pequeño el nuevo nombre
del archivo bajo el cursor. Renombra un archivo allí donde está; para mover un archivo, o para renombrar varios
según una máscara, use `F6`.

## Renombrado múltiple

`Alt+A`, o *Archivo > Herramientas de renombrado > Renombrado múltiple*, renombra los archivos marcados según un
patrón. La lista de la mitad inferior muestra cada nombre nuevo antes de hacer nada, y la línea que hay debajo dice
qué falla cuando un nombre no se puede usar: un nombre vacío, un nombre que contiene `/`, dos archivos con el mismo
nombre, o un nombre que ya está ocupado.

![El cuadro Renombrado múltiple: las máscaras, buscar y reemplazar, las opciones, el contador y la lista de nombres antiguos y nuevos](shots/multi-rename.svg)

Un nombre nuevo se forma en tres pasos.

**Las máscaras.** *Máscara de nombre* construye el nombre y *Máscara de extensión* la extensión. El texto se toma
tal cual, y un marcador entre corchetes se sustituye:

| Marcador | Representa |
|---|---|
| `[N]` | El nombre antiguo sin su extensión |
| `[N3]` | Su tercer carácter |
| `[N2-5]` | Sus caracteres del segundo al quinto |
| `[N2-]` | Desde el segundo carácter en adelante |
| `[N2,4]` | Cuatro caracteres a partir del segundo |
| `[N-3-]` | Los tres últimos caracteres |
| `[E]` | La extensión antigua, recortada de las mismas maneras |
| `[P]` | El nombre del directorio en que está el archivo, recortado de las mismas maneras |
| `[C]` | Un contador, según *Contador*, *Paso* y *Dígitos* |
| `[C10+5:3]` | Un contador que empieza en 10, avanza de 5 en 5 y tiene tres dígitos: 010, 015, 020 |
| `[Y]` `[M]` `[D]` `[h]` `[m]` `[s]` | La fecha y hora de modificación del archivo |
| `[[]` `[]]` | Un `[` y un `]` |

Una máscara de extensión vacía deja el nombre sin punto.

**Buscar y reemplazar.** *Buscar* y *Reemplazar por* actúan sobre el nombre completo que formaron las máscaras.

- *Expresión regular* toma la búsqueda como una expresión regular; el reemplazo puede entonces usar `\1` para un
  grupo.
- *Distinguir mayúsculas* distingue las mayúsculas de las minúsculas.
- *Solo la 1ª coincidencia* reemplaza una coincidencia en cada nombre, no todas.

**Mayúsculas y minúsculas.** *Sin cambios*, *minúsculas*, *MAYÚSCULAS*, *Cada Palabra* o *Solo la primera*.

*Limpiar nombres* repara los nombres antes de los tres pasos: los bytes que no son UTF-8 se leen en la *Página de
códigos* que elija, los caracteres de control pasan a ser `_`, y los nombres de un mismo directorio que solo se
diferencian en mayúsculas y minúsculas se numeran.

Un archivo cuyo nombre resulta igual se deja como está. Los nombres que se intercambian entre los archivos, `a` por
`b` y `b` por `a`, se renombran correctamente.

### Nombres que necesitan limpieza

*Archivo > Herramientas de renombrado > Marcar nombres erróneos* marca todos los archivos del panel cuyo nombre
cambiaría *Limpiar nombres*: un nombre que no es UTF-8 válido, uno escrito en una forma Unicode descompuesta, uno
que contiene un carácter de control, y los nombres que solo se diferencian de otro en las mayúsculas. `Alt+A` con
*Limpiar nombres* activada los renombra después.

## Borrar

`F8`, o `Del` con la línea de comandos vacía, borra la selección tras preguntar. `Shift+F8`, `Shift+Del` o
*Archivo > Eliminar un archivo* borra el archivo bajo el cursor, esté marcado lo que esté.

![El cuadro Eliminar preguntando si se debe eliminar un archivo, con la opción Borrado recursivo](shots/erase.svg)

- *Borrado recursivo* borra los directorios con todo su contenido sin preguntar por cada uno.
- *Mover a la Papelera* se muestra cuando la [Papelera](drives.md#la-papelera) está en uso. Si no está activada, los
  archivos se borran definitivamente.

Sin *Borrado recursivo* se le pregunta por un directorio que no está vacío y por los archivos en los que no puede
escribir; cada pregunta puede responderse para todos los demás. Qué preguntas se hacen se ajusta en la página
[Confirmaciones](settings.md#confirmaciones) de los ajustes.

Un borrado largo puede enviarse a segundo plano, igual que una copia.

## Deshacer

`Ctrl+Z`, o *Archivo > Deshacer operación*, deshace la última operación con archivos, y al pulsarlo de nuevo la
anterior, hasta cincuenta. Dice lo que va a hacer y pregunta primero.

| Operación | Lo que hace Deshacer |
|---|---|
| Una copia, `F5` o un pegado | Quita lo que creó la copia, pero solo los archivos que nada ha cambiado desde entonces: a la Papelera en el disco, definitivamente en otros lugares |
| Un traslado, `F6` o cortar y pegar | Devuelve los archivos a su sitio |
| Un renombrado, `F6`, `Alt+F6`, `Shift+F6` o `Alt+A` | Devuelve los nombres antiguos |
| Borrar a la [Papelera](drives.md#la-papelera) | Restaura los archivos desde la Papelera |
| El nuevo directorio de `F7` | Lo quita, si sigue vacío |

Un archivo que una copia o un traslado reemplazó se pierde definitivamente, y la pregunta dice cuántos hubo. No se
pueden deshacer el borrado definitivo, los atributos ni los enlaces, ni tampoco una copia o un traslado hacia o
desde un archivo comprimido. La lista de operaciones dura hasta que Navigator se cierra y la comparten todas las
ventanas del gestor de archivos. Mientras la línea de comandos tiene texto, `Ctrl+Z` se deja a la línea de
comandos.

## Atributos de archivo

`Alt+E` cambia los atributos de la selección. Solo se aplica lo que usted cambia, de modo que los archivos que se
diferencian en otros aspectos conservan sus diferencias. *Recursivo* aplica el cambio también a todo lo que hay
dentro de los directorios.

![El cuadro Atributos de archivo en su página Modo: los bits de permiso, el modo octal, el usuario, el grupo y la fecha](shots/file-attributes.svg)

- *Modo* tiene los permisos: una cuadrícula de lectura, escritura y ejecución para el propietario, el grupo y los
  demás, lo mismo como número octal, el propietario y el grupo, y la fecha y la hora. En la cuadrícula, `R`, `W` y
  `X` marcan una fila entera.
- *ACL* lista las entradas de control de acceso que van más allá del modo, y las añade, edita y quita.
- *Xattrs* lista los atributos extendidos.
- *Indicadores* tiene los indicadores del sistema de archivos, como inmutable y solo anexar.

Una casilla que muestra `?` significa que los archivos difieren en ella; déjela como está para conservar cada
archivo tal cual.

### Entradas ACL

*Añadir* y *Editar* en la página *ACL* abren una entrada. *Tipo* dice si nombra a un usuario o a un grupo,
*Nombre* elige cuál, y *Permisos* son *Lectura*, *Escribir* y *Ejecutar*. *Predeterminada, heredada por los nuevos*
la convierte en una entrada predeterminada de un directorio: lo que se crea dentro del directorio la hereda.

### Atributos extendidos

*Añadir* y *Editar* en la página *Xattrs* abren un atributo, su *Nombre* y su *Valor*. Un valor es texto, o `0x`
seguido de dígitos hexadecimales, o `0s` seguido de base64. Las comillas alrededor de un valor lo mantienen como
texto.

## Enlaces

`Shift+F5` crea enlaces a la selección en el directorio que indique.

![El cuadro Crear enlace: dónde va el enlace, simbólico o duro, y la opción Enlace relativo](shots/links.svg)

- *Enlace simbólico* crea un archivo pequeño que contiene la ruta del original. Puede apuntar a un directorio, y a
  otro disco.
- *Enlace duro* da a un archivo un segundo nombre. Solo funciona con archivos, y solo en el mismo sistema de
  archivos.
- *Enlace relativo* escribe la ruta relativa al enlace, de modo que el enlace y el original pueden moverse juntos.
  Solo se aplica a los enlaces simbólicos.

*Archivo > Enlaces* tiene más: editar adónde apunta un enlace, hacer enlaces relativos o absolutos, marcar enlaces
rotos y mostrar todos los nombres que tiene un archivo con enlaces duros.

### Cambiar adónde apuntan los enlaces

*Archivo > Enlaces > Editar destino* cambia los enlaces simbólicos seleccionados.

- Con un enlace seleccionado, una línea contiene su destino para que lo edite. *Enlace relativo* escribe el nuevo
  destino relativo al enlace.
- Con varios, *Buscar* y *Reemplazar por* cambian la misma parte de cada destino, que es lo que necesita un árbol
  que se ha movido.

*Hacer relativo* y *Hacer absoluto* reescriben el destino de cada enlace seleccionado de la otra forma, llegando al
mismo archivo. *Marcar enlaces rotos* marca todos los enlaces del panel que no apuntan a ninguna parte: los que
llevan `!` en la lista cuando esta no muestra iconos.

### Todos los nombres de un archivo

Un archivo con enlaces duros tiene varios nombres, quizá en directorios distintos. *Archivo > Enlaces > Mostrar
enlaces duros* encuentra todos los nombres que tiene en su sistema de archivos el archivo bajo el cursor y los
lista en el panel, igual que [Buscar archivo](panels.md#buscar-archivo) lista lo que encontró; `Enter` sobre `..`
vuelve atrás. Los directorios que no puede leer se pasan por alto, así que pueden encontrarse menos nombres de los
que tiene el archivo. La columna *Enlaces* de la vista detallada muestra cuántos nombres tiene un archivo.

## Dividir y unir

*Archivo > Dividir/unir* actúa sobre el archivo bajo el cursor, y el nombre del archivo decide cuál de las dos
cosas hace.

### Dividir

Cualquier archivo normal se divide en partes llamadas `NAME.001`, `NAME.002` y así sucesivamente, en el directorio
que indique.

![El cuadro Dividir archivo: dónde van las partes, el tamaño de una parte y la opción del archivo de suma](shots/split.svg)

- *Tamaño parte* es el tamaño de cada parte: un número de bytes, o un número seguido de `K`, `M` o `G`, como
  `100M` o `1.44M`.
- *Escribir archivo de suma (.crc)* escribe además `NAME.crc`, que contiene el nombre, el tamaño y la suma de
  verificación del archivo. Con él se puede comprobar el archivo unido.

Un archivo que no es mayor que una parte no se divide. Total Commander, Double Commander y 7-Zip pueden unir estas
partes.

### Unir

Sobre una parte (`NAME.001`) o sobre el `NAME.crc` de un conjunto, la orden vuelve a juntar el archivo en el
directorio que indique. Lee las partes en orden hasta que falta una. Con un archivo `.crc` comprueba además el
resultado; si la suma de verificación no coincide, el archivo se conserva y se le avisa.

## Codificar y decodificar UU

La codificación UU convierte cualquier archivo en texto plano que puede enviarse allí donde solo se admite texto.

### Codificar

`Ctrl+F7` codifica el archivo bajo el cursor en `NAME.uue`. Un archivo grande se escribe en secciones, un archivo
por cada una.

![El cuadro Codificar UU: el archivo que se escribe, los prefijos, el nivel de suma, las líneas por sección y los finales de línea](shots/uu-encode.svg)

- *Prefijos* añade líneas antes de los datos: la fecha y hora del archivo, la tabla de caracteres usada y
  estadísticas.
- *Nivel de suma* añade sumas de verificación para que al decodificar se puedan detectar daños: ninguna, del
  archivo entero, de cada sección, de cada línea, o la de 64 bits.
- *Líneas por sección* es cuántas líneas de datos van en una sección.
- *Formato del archivo* elige cómo terminan las líneas: como en DOS o como en UNIX.

### Decodificar

`Ctrl+F8` decodifica el archivo bajo el cursor en el directorio que indique. Un archivo puede contener varios
archivos codificados y sus secciones en cualquier orden.

- *Comprobar existentes* pregunta antes de reemplazar un archivo que ya está allí.
- *Mostrar mensajes de error* muestra cada error encontrado en los datos.
- *Guardar archivos dañados* escribe un archivo aunque sus datos estuvieran dañados.

## Sumas de verificación

Una lista de sumas de verificación contiene un resumen (digest) de cada archivo, para que más adelante se pueda
comprobar si los archivos se han dañado o han cambiado.

![El cuadro Calcular sumas de verificación: cinco algoritmos, una lista o una lista por archivo, y el nombre de la lista](shots/checksums.svg)

*Archivo > Codificación > Sumas de verificación > Calcular* calcula el hash de los archivos marcados y de todo lo
que hay dentro de un directorio marcado.

- *Algoritmo* es *MD5*, *SHA-1*, *SHA-256*, *SHA-512* o *BLAKE2b*.
- *Una lista para todos* escribe una sola lista, con el nombre de la línea *Archivo lista*. *Una lista por archivo*
  escribe una lista junto a cada archivo.

*Verificar* lee las listas marcadas, o la lista bajo el cursor, vuelve a calcular el hash de los archivos que
nombran e informa de cuántos coincidieron. Los archivos que no coincidieron, o que faltan, se listan en
*Problemas*.

Las listas son las que escriben y comprueban `md5sum`, `sha256sum` y sus parientes, así que cada lado puede
verificar las del otro. El algoritmo de una lista se deduce de su nombre, como `.sha256sum`, `.sha256` o
`SHA256SUMS`, y si no, de la longitud de sus resúmenes.

## Cifrado

*Archivo > Codificación > Cifrado* cifra y descifra archivos con GnuPG (`gpg`) o `age`. Un programa que no está
instalado aparece en gris.

![El cuadro Cifrar archivos: el programa, una frase de paso o las claves de los destinatarios, y dos opciones](shots/encryption.svg)

*Cifrar* actúa sobre los archivos marcados y todo lo que hay dentro de un directorio marcado. Cada archivo se
escribe junto a sí mismo como `NAME.gpg` o `NAME.age`.

- *Programa* es *GnuPG (gpg)* o *age*.
- *Cifrar para* una *Frase de paso*, escrita dos veces, o para *Claves de destinatarios*. Los destinatarios se
  separan con espacios: ID de clave o huellas para gpg, claves o archivos de claves para age. *Claves* elige entre
  las claves de gpg.
- *Armadura ASCII* escribe los archivos cifrados como texto; gpg los llama `NAME.asc`.
- *Eliminar originales* quita cada archivo una vez escrita su copia cifrada.

*Descifrar* actúa sobre los archivos cifrados marcados, o sobre el que está bajo el cursor, y escribe cada uno
junto a sí mismo con su nombre sin la terminación. La frase de paso solo se pide cuando un archivo la necesita, y
una sola vez para todos.

## Convertir texto

*Archivo > Codificación > Convertir texto* reescribe los archivos de texto marcados, o el que está bajo el cursor,
en otra codificación o con otros finales de línea. Cada archivo se modifica en su sitio.

![El cuadro Convertir archivos de texto: la codificación que se escribe, cómo leer los demás archivos y los finales de línea](shots/convert-text.svg)

- *Codificación* es la codificación en la que se escriben los archivos.
- *Leer no UTF-8 como* es la codificación que se supone para un archivo que no es UTF-8 y no tiene marca de orden
  de bytes. Si no se elige ninguna, ese archivo se deja como está.
- *Finales de línea*: *Mantener de cada línea*, *LF (Unix)*, *CRLF (DOS, Windows)* o *CR (Mac clásico)*.
- *Conservar horas de archivo* da a cada archivo reescrito la hora que tenía.

Un archivo que parece binario, uno cuyo texto no puede escribirse en la codificación elegida y un archivo muy
grande se dejan como están, y se le dice por qué. Un archivo que quedaría igual no se escribe.

## Abrir con

*Archivo > Abrir con* abre el archivo bajo el cursor en una de las aplicaciones del escritorio, elegida de una
lista de las que manejan su tipo, con la habitual en primer lugar.

- *Otras aplicaciones* lista todas las demás aplicaciones instaladas.
- *Establecer predeterminado* elige la aplicación con la que se abrirá ese tipo a partir de ahora, y no abre nada.
- *Comando* pide una línea de comandos propia. `!.!` en ella representa el archivo; sin él, el nombre del archivo
  va al final. El comando se ejecuta en la consola, y cada extensión guarda un historial de los comandos usados.

Necesita `gio` del escritorio o las herramientas de KDE; vea *Integración con el escritorio* en la página
[Comunicaciones](settings.md#comunicaciones) de los ajustes. Un archivo de un servidor se descarga primero. Lo que
cambia una aplicación no se devuelve; lo que cambia un *Comando* sí, cuando el comando termina.

`Enter` sobre un archivo que ninguna entrada de `extensions.ini` acepta también lo abre en la aplicación del
escritorio, mientras *Otros archivos al escritorio* esté activada en la página [Paneles](settings.md#paneles).

## Imprimir

`Ctrl+F9`, o *Archivo > Imprimir*, imprime los archivos seleccionados tras preguntar. Van a la impresora del
sistema mediante `lp`, o `lpr` donde no hay `lp`, que imprimen en `$PRINTER` o en la impresora predeterminada. Los
directorios se pasan por alto, y cada archivo se desmarca una vez enviado a la impresora. El editor imprime su
texto con `F8`.
