# Cliente IRC

![La ventana de una red IRC: una pestaña para su estado, una para cada canal y cada conversación privada, las líneas de un canal con sus miembros al lado, y la línea donde se escribe](shots/irc-channel.svg)

El cliente IRC habla IRC como lo hace mIRC: una ventana por red, con una pestaña para el estado de la red y otra para
cada canal y cada conversación privada (una *query* en IRC). Los miembros de un canal aparecen junto a sus líneas, y
lo que se escribe en la línea de abajo se dice en la pestaña visible, o se ejecuta si es un `/command`.
*Utilidades > Complementos > Cliente IRC* ofrece:

| Entrada | Qué hace |
|---|---|
| *Conectar...* | Una red guardada, o un servidor escrito a mano (`irc.example.net`, `irc.example.net:6667`, `irc.example.net:+6697`) con el apodo que se va a usar |
| *Redes...* | Las redes guardadas: sus servidores, apodos, contraseñas y los canales a los que se unen |
| *Transferencias* | Los archivos recibidos y enviados por DCC, cuánto lleva cada uno o cómo terminó |

Una red ya abierta se trae al frente en lugar de abrirse otra vez. A un servidor escrito sin puerto se llega con TLS
en el 6697; `+` delante de un puerto pide TLS en él, y el 6697 y el 7000 lo tienen siempre.

## La ventana de IRC

Las pestañas están en la línea superior: primero el estado de la red, luego los canales y las conversaciones privadas
en el orden en que se abrieron. Una pestaña con algo nuevo queda marcada; un canal en el que el cliente ya no está se
muestra entre corchetes. La línea bajo las pestañas es el tema del canal, o, en el estado, el servidor y su retardo.

| Tecla | Qué hace |
|---|---|
| `Enter` | Decir lo escrito, o ejecutar el `/command` |
| `Up`, `Down` | Lo que se escribió antes en esta pestaña |
| `Tab` | Completar la palabra antes del cursor: un apodo (primero los que hablaron últimos; al principio de la línea seguido de `: `), un `#channel` o un `/command`. Otro `Tab` ofrece el siguiente |
| `PgUp`, `PgDn` | Desplazar las líneas; con la vista desplazada, lo que llega se cuenta abajo a la derecha |
| `Ctrl+End` | Volver a la línea más reciente |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | La pestaña siguiente, la anterior |
| `Alt+1`...`Alt+9` | La pestaña de ese número |
| `Ctrl+W` | Cerrar la pestaña: se abandona un canal, se olvida una conversación privada; en el estado, se cierra la ventana |

Cada pestaña conserva lo que se dejó a medio escribir en ella. El menú *IRC* de la ventana tiene *Unirse...*,
*Conversación privada...*, *Apodo...*, *Ausente*, *Lista de canales*, las pestañas, *Hablar en privado* y *Whois del
apodo* para el apodo bajo el cursor de la lista, *Reconectar*, *Desconectar* y *Cerrar*; `Enter` sobre un apodo de la
lista abre una conversación privada con él. Cerrar una ventana conectada pregunta primero y después abandona la red
con el mensaje de salida.

Una línea que no empieza por `/` se dice en la pestaña. Estos comandos son los del propio cliente; cualquier otro se
envía al servidor tal como se escribe (`/knock #channel` es `KNOCK #channel`), y `//text` dice el texto, barra
incluida.

| Comando | Qué hace |
|---|---|
| `/join #channel [key]` | Unirse a un canal (se puede omitir `#`); varios separados por comas |
| `/part [#channel] [reason]` | Abandonar el canal |
| `/msg nick text`, `/query nick [text]` | Decir algo en privado; `/query` abre su pestaña |
| `/me text` | Una acción: *\* me saluda* |
| `/notice target text`, `/ctcp nick command` | Una notice, una consulta CTCP (`VERSION`, `PING`, `TIME`) |
| `/nick newnick` | Cambiar de apodo |
| `/topic [text]` | Mostrar o poner el tema del canal |
| `/kick nick [reason]`, `/ban nick`, `/kb nick [reason]` | Expulsar, vetar (un apodo se convierte en `nick!*@*`), ambas cosas |
| `/op`, `/deop`, `/voice`, `/devoice nick...` | Dar o quitar `@` y `+` |
| `/mode [target] modes`, `/invite nick [#channel]` | Modos; una invitación |
| `/whois nick`, `/names [#channel]`, `/list [mask]` | Quién es alguien; quién está en un canal; los canales del servidor |
| `/away [text]`, `/back` | Ausente con un mensaje, y de vuelta |
| `/dcc send nick [file]`, `/dcc chat nick` | Enviar un archivo, ofrecer un chat (véase *DCC* más abajo) |
| `/clear`, `/close` | Vaciar la pestaña (aquí, no su registro); cerrarla |
| `/quit [reason]` | Abandonar la red; la ventana se queda |
| `/raw line` | Enviar una línea al servidor tal cual |

La negrita y los colores que envían otros se muestran como los muestra mIRC (el ajuste *Colores de mIRC* los
desactiva). Para enviarlos, escriba `%B` para negrita, `%C` y un número de color para color (`%C4red`), `%I` cursiva,
`%U` subrayado, `%R` inverso, `%O` para terminarlos todos, y `%%` para un signo de porcentaje: `Ctrl+B` y `Ctrl+K` son
teclas del propio Navigator.

Una línea que nombra el apodo, o alguna de las *Palabras resaltadas*, es un resaltado: se pinta como tal, su pestaña
se marca, suena el timbre del terminal y, mientras el terminal no está al frente, una notificación del escritorio lo
avisa. Un mensaje privado cuenta como uno.

## Redes

*Redes...* lista las redes guardadas, en `networks.toml` en el directorio de datos del complemento
(`~/.local/share/navigator/plugin-data/irc/`). *Añadir...* y *Editar...* abren una red:

- *Servidores*: se prueban por turno, separados por comas, escritos como los acepta *Conectar...*.
- *Apodo* y *Apodos alternativos*: el apodo que se toma, y los que se prueban cuando está ocupado (después, el apodo
  con `_` añadido). Si se deja vacío, el apodo es el del ajuste *Apodo*.
- *Nombre de usuario*, *Nombre real*: lo que muestra `WHOIS`.
- *SASL*: iniciar sesión en los servicios de la red antes de unirse a nada -- *PLAIN* con la *Cuenta* (si no, el
  apodo) y su contraseña, o *EXTERNAL* con el *Certificado* de cliente (un archivo PEM con su clave, que TLS también
  presenta).
- Las contraseñas de *Servidor*, *SASL* y *NickServ*: guardadas en el llavero del escritorio, nunca en el archivo. Sin
  llavero no se guarda nada, y las contraseñas de SASL y NickServ se piden al conectar con la red.
- *Unirse automát.*: los canales a los que se une al conectar, separados por comas; `#channel key` para uno con
  clave.
- *Comandos*: escritos al conectar, antes de unirse: `/mode me +x; /msg HostServ ON`, separados por `;`.
- *Identificarse ante NickServ*: `IDENTIFY` enviado a NickServ al conectar, para una red sin SASL.
- *Conectar al iniciar*: se conecta cuando arranca Navigator (con el ajuste *Conectar al iniciar* activado).

Una conexión que se cae se vuelve a establecer, tras una espera que crece cada vez, y se vuelve a entrar en los
canales en los que se estaba. A un servidor callado durante dos minutos se le pregunta si sigue ahí; callado dos
minutos más, se abandona y se vuelve a conectar. Lo que se envía sale al ritmo del servidor, de modo que un pegado
largo no se toma por flood.

*Opciones > Guardar escritorio* guarda la ventana de cada red y sus pestañas: al cargar el escritorio se vuelve a
conectar y a entrar en los canales.

## Registros

Las líneas de cada pestaña se escriben en `logs/NETWORK/TAB/YYYY-MM-DD.log` en el directorio de datos del
complemento, como texto plano, una por línea -- `12:00:05 <ada> morning all` --, que `F3` muestra. Cuando una pestaña
se vuelve a abrir, sus últimas líneas se leen de sus registros, encima de una línea *Líneas del registro*. *Registro
por pestaña* desactiva los registros.

## DCC

DCC envía archivos, y chats, directamente entre dos clientes, sin pasar por el servidor.

- Por un archivo ofrecido se pregunta, con su nombre y su tamaño. Aceptado, va al *Directorio de descargas* -- si no,
  al directorio de descargas del escritorio, y si no, a `downloads` en el directorio de datos del complemento --, con
  un nombre propio cuando ya hay uno con ese nombre; cuando hay un archivo más corto con ese nombre, se pide el resto.
- `/dcc send nick file`, o *Enviar por IRC DCC...* sobre un archivo en el menú contextual de un panel, ofrece un
  archivo; `/dcc send nick` solo pregunta cuál, proponiendo primero el archivo bajo el cursor del panel.
- `/dcc chat nick`, o un chat ofrecido y aceptado, abre una pestaña llamada `=nick`, donde lo escrito va directamente
  al otro.
- *Transferencias* lista cada transferencia: recibida (`<-`) o enviada (`->`), cuánto lleva, a qué velocidad, o cómo
  terminó. `Del` cancela la que está bajo el cursor.

Detrás de un router, el otro cliente tiene que poder llegar a este: ponga los *Puertos DCC* (`5000-5010`) y
rediríjalos a este equipo, y la *Dirección DCC* a la dirección que se ve desde fuera.

## Ajustes

*Opciones > Ajustes > Cliente IRC* tiene el *Apodo* y el *Nombre real* predeterminados, el *Mensaje de salida*, las
*Palabras resaltadas* (separadas por comas), cómo se muestra la hora de cada línea (*Formato de hora*, como `%H:%M`;
vacío para ninguna), cuántas líneas guarda cada pestaña, y los interruptores: *Colores de mIRC*, *Pitido al
resaltar*, *Notificar al resaltar*, *Registro por pestaña* y *Conectar al iniciar*; y de DCC, el *Directorio de
descargas*, los *Puertos DCC* y la *Dirección DCC*.
