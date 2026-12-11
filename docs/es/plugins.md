# Complementos

Un complemento es código escrito por alguien que no son los autores de Navigator, que Navigator carga al iniciarse.
Un complemento puede añadir órdenes, elementos de menú, ventanas, ajustes, columnas de panel, conexiones y formatos de
archivo comprimido, o rechazar una operación (un complemento puede, por ejemplo, impedir que se borren ciertos
archivos). Los complementos no forman parte de DOS Navigator, que no tenía ninguno.

**Un complemento se ejecuta con sus permisos**: puede leer y cambiar todo lo que usted puede. Instale complementos
desde el catálogo, cuyos complementos alguien ha leído, o de personas en las que confíe.

Todo cambio en los complementos surte efecto la próxima vez que se inicia Navigator. Navigator nunca carga ni descarga
un complemento mientras se ejecuta.

## Dónde añaden los complementos a los menús

Los complementos no alargan los menús de Navigator. Un juego está en `≡ > Juegos`, que ocupa el lugar de *Juego* en
cuanto se instala un complemento de juego, con el juego propio de Navigator el primero. Lo que un complemento añade a
otro menú está en el submenú *Complementos* de ese menú (`Utilidades > Complementos`, `Disco > Complementos`), igual
que lo que añade a un menú del clic derecho está en el submenú *Complementos* de ese menú. Cada uno aparece solo
cuando algún complemento ha puesto algo en él.

Una función que formaba parte de Navigator antes de convertirse en uno de [los complementos propios de
Navigator](#los-complementos-propios-de-navigator) conserva su antiguo lugar: *Archivo > Proyectos*, *Archivo > Codificación > Cifrado*, *Editor > Opciones > Vista previa dividida*, *Editor > Servidor de lenguaje*, *Disco >
Tamaños de directorios* y las entradas de *Utilidades > Conexión* y *Utilidades > Shell remoto*.

## Los complementos propios de Navigator

Los autores de Navigator escriben también estos complementos, pero no forman parte de los paquetes de Navigator:
instale uno desde [el catálogo](#el-catálogo) o con `nav plugin install ID`. Una vez instalado, su manual aparece bajo
*Complementos* al final del índice de la ayuda.

| Complemento | Lo que añade |
|---|---|
| `ftp`, `smb`, `s3`, `rclone` | Servidores FTP y FTPS, recursos compartidos de Windows y Samba, Amazon S3 y almacenamiento compatible, y todos los remotos de rclone |
| `containers`, `k8s` | Contenedores de Docker y Podman, dispositivos Android por adb, pods de Kubernetes |
| `documents` | reStructuredText, PDF, EPUB, Word, OpenDocument y otros mostrados como una página por `F3` |
| `encryption` | *Archivo > Codificación > Cifrado*, con GnuPG o age |
| `dirsizes` | *Disco > Tamaños de directorios*: lo que ocupa el espacio bajo un directorio |
| `preview` | *Editor > Opciones > Vista previa dividida*: Mostrar un texto Markdown o HTML representado junto a sí mismo |
| `lsp` | *Editor > Servidor de lenguaje*: Abrir el texto en el servidor de lenguaje que lsp.ini indica para él |
| `api` | *Utilidades > Complementos > Cliente API*: peticiones HTTP enviadas y guardadas como las guarda Bruno, con entornos e historial; importación de Postman, OpenAPI y cURL |
| `irc` | *Utilidades > Complementos > Cliente IRC*: IRC al modo de mIRC, una pestaña por canal y por conversación privada, con registros y transferencias de archivos por DCC |
| `projects` | *Archivo > Proyectos*: el árbol de una carpeta junto al editor, sus archivos en pestañas |
| `processes`, `services` | La lista de procesos y el monitor del sistema; los servicios del sistema |
| `git`, `vcs` | El registro, los commits y las ramas de git; letras de estado para git, Mercurial, Subversion y Jujutsu |

El catálogo enumera el resto: copias de seguridad, instantáneas, bóvedas, etiquetas, fotos, música, herramientas PDF,
un reproductor de música, tareas cron, un recurso compartido web, un asistente y juegos.

## El cuadro Complementos

`Opciones > Complementos` enumera cada complemento, con su versión y su estado:

| Estado | Lo que significa |
|---|---|
| En ejecución | Cargado y funcionando |
| No | Deshabilitado; Navigator no lo carga |
| Fallido | Produjo un error al cargarse o iniciarse, y se dejó fuera. Las líneas bajo la lista dicen por qué, primero; [`Por qué`](#cuando-falla-un-complemento) muestra el informe completo |
| Para otro Navigator | Se escribió para otra versión de Navigator, o de su interfaz de complementos, y no se carga |
| Activo al reiniciar, Inactivo al reiniciar, Eliminado al reiniciar, *versión* al reiniciar | Un cambio que espera a que Navigator se inicie de nuevo |

Las líneas bajo la lista tratan del complemento bajo el cursor: por qué falló o se deja fuera, si es así, luego su
descripción, su categoría y etiquetas, y después de dónde viene: instalado por Navigator, instalado con pip o un
directorio en `plugins/` junto a `navigator.ini`.

| Botón | Lo que hace |
|---|---|
| Habilitar, Deshabilitar | Activa o desactiva el complemento a partir del próximo inicio. Se escribe en `navigator.ini`, bajo `[plugins]` |
| Eliminar | Elimina un complemento que instaló Navigator, y pregunta si eliminar también sus ajustes, sus tablas en la base de datos y sus archivos. Un complemento instalado con pip se elimina con pip; uno en `plugins/`, borrando su directorio |
| Instalar | Instala un complemento desde un archivo o una dirección (véase más abajo) |
| Catálogo | Abre [el catálogo](#el-catálogo) |
| Ajustes | Abre la página del complemento en `Opciones > Ajustes`, para un complemento en ejecución que tenga una |
| Por qué | Para un complemento que falló o se deja fuera: [por qué](#cuando-falla-un-complemento), completo |
| Reiniciar | Inicia Navigator de nuevo, conservando las ventanas del escritorio, para que los cambios surtan efecto. Pregunta por los textos sin guardar y el trabajo en segundo plano igual que al salir |
| Cerrar | Cierra el cuadro. Lo que hicieron los botones se conserva |

## Cuando falla un complemento

`Por qué` abre un cuadro con el motivo por el que falló el complemento y, debajo, el informe que Navigator escribió en
`errors.log` (junto a su base de datos) cuando el complemento produjo un error al importarse, registrarse o iniciarse:
el error y las líneas de código de las que vino, siendo la última línea el propio error. `Copiar` pone el motivo y el
informe en el portapapeles, para enviarlos a quien mantenga el complemento. Un complemento dejado fuera antes de que
se ejecutara nada de su código (no se pudo leer su `plugin.toml`, o es para otro Navigator) no tiene informe: el
motivo es todo lo que hay.

Motivos frecuentes:

| Motivo | Qué hacer |
|---|---|
| `loading: ModuleNotFoundError: No module named ...` | El complemento necesita una biblioteca que no está instalada. Reinstálelo desde el catálogo, que instala lo que necesita, o instale la biblioteca |
| `... is not an installed package` | Un punto de entrada nombra un paquete que Python no encuentra: un complemento eliminado con pip, pero no del todo. Reinstálelo o elimínelo con pip |
| `... has the id` | Dos complementos tienen el mismo id; se carga el primero que se encuentra y el otro se deja fuera |

## El catálogo

`Catálogo` lee el índice de complementos, la lista de complementos que los mantenedores de Navigator han leído, y los
muestra en una cuadrícula tan grande como permita la pantalla. Escriba en `Buscar` (o simplemente escriba en la
cuadrícula) para quedarse con los complementos que tienen cada palabra escrita en su nombre, descripción o etiquetas.
`Categoría` se queda con los de un tipo: archivos y unidades, visores y documentos, desarrollo, sistema, multimedia,
productividad, IA, juegos, o todos. Cada fila muestra:

| Columna | Lo que muestra |
|---|---|
| Estado | *Instalado*, *Actualización* (ha salido una versión más nueva que la suya), *No disponible* (ninguna versión sirve para este Navigator, Python u ordenador), o nada: no instalado |
| Complemento, Nombre | El id del complemento y su nombre |
| Categoría | Qué tipo de complemento es (en una pantalla bastante ancha; si no, se muestra bajo la cuadrícula) |
| Última | Su versión más reciente que sirve para este Navigator, Python y ordenador |
| Instalado | La versión que usted tiene, si tiene alguna |
| Descripción | Lo que hace (en una pantalla bastante ancha; si no, se muestra bajo la cuadrícula) |

Los complementos instalados se dibujan en el color de resaltado de la lista, las actualizaciones en negrita y los no
disponibles atenuados. Haga clic en el título de una columna para ordenar por ella, y otra vez para invertir el orden.
La línea sobre la cuadrícula cuenta los complementos listados, cuántos están instalados y cuántos tienen una
actualización. Bajo la cuadrícula están la descripción del complemento bajo el cursor, su categoría y etiquetas, y lo
que hay instalado de él.

El botón de al lado dice lo que hará: `Instalar` instala la versión adecuada más reciente, `Actualizar` sustituye su
versión por ella, y dice `Instalado` (y no hace nada) cuando tiene la última. Un doble clic en una fila, o Intro sobre
ella, hace lo mismo. El catálogo sigue abierto y su fila pasa a *Instalado*, para que pueda seguir con el siguiente
complemento. `Actualizar todos`, arriba, actualiza cada complemento que tenga una actualización, uno tras otro bajo
una barra de progreso; `Cancelar` se detiene en cuanto termina el complemento que se está instalando, y un complemento
que falla se indica al final mientras los demás se actualizan igualmente. Lo instalado funciona desde el próximo
inicio de Navigator: al cerrar el catálogo se vuelve al cuadro Complementos, donde `Reiniciar` lo hace.

Cada complemento y cada biblioteca que necesita se descargan y se comprueban con la suma de verificación que da el
índice; un archivo que difiere se rechaza. El índice está firmado, y Navigator comprueba la firma cuando `gpg` está
instalado. Cuando la línea al pie del catálogo dice que el índice no está verificado, Navigator no pudo comprobarlo, y
confía en la conexión segura y en las sumas de verificación.

## Instalar desde un archivo

`Instalar` pide el wheel de un complemento (un archivo `.whl`), un `.zip` de su paquete o una dirección `https://` de
cualquiera de ellos. Nadie ha revisado un complemento instalado así, de modo que Navigator pregunta antes de
instalarlo.

## Desde la línea de órdenes

La orden `nav plugin` hace lo mismo sin abrir Navigator:

```
nav plugin list                    cada complemento y su estado
nav plugin search WORDS            los complementos del catálogo con esas palabras (--category ID: de un tipo)
nav plugin install NAME            un complemento del catálogo (NAME==VERSION para una versión concreta)
nav plugin install FILE.whl        un complemento desde un archivo o una dirección https://, tras preguntar
nav plugin update                  versiones más nuevas de lo que instaló el catálogo
nav plugin disable NAME            y enable
nav plugin remove NAME             --purge elimina también sus ajustes, tablas y archivos
nav plugin info NAME               lo que el complemento dice de sí mismo, y dónde está
```

`nav --no-plugins` inicia Navigator sin ningún complemento, lo que ayuda cuando un complemento impide que Navigator
funcione.

## Dónde se guardan los complementos

Navigator guarda los complementos que instala en `~/.local/share/navigator/plugins/` (bajo `$XDG_DATA_HOME` cuando
está definida), y los archivos propios de un complemento en `~/.local/share/navigator/plugin-data/`. Navigator no
carga ningún complemento desde un directorio que otro usuario pueda cambiar. Las páginas de ayuda de un complemento
aparecen en la página de índice de esta ayuda, bajo *Complementos*.
