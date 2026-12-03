# Copiar y pegar en Navigator

Copiar y pegar dentro de un programa de terminal es menos sencillo de lo que parece. Navigator no tiene una ventana
propia, así que no puede comunicarse directamente con el portapapeles del escritorio como lo hace un editor gráfico.
Tiene dos formas de llegar a él:

- **Una pequeña herramienta de portapapeles** instalada en el equipo (`xclip` o `xsel` en X11, `wl-clipboard` en
  Wayland). Navigator le entrega el texto y la herramienta lo pone en el portapapeles. Esta es la forma fiable.
- **El terminal.** Navigator puede pedir al terminal que ponga texto en el portapapeles o que lo lea. Algunos
  terminales lo hacen, otros preguntan antes y otros ignoran la petición por completo.

Además, los terminales se reservan algunas teclas, de modo que una tecla que copia en un terminal puede no llegar
nunca a Navigator en otro. Esta guía explica qué funciona y dónde, y cómo configurarlo todo para que simplemente
funcione.

## Inicio rápido

1. **Instale una herramienta de portapapeles.** Averigüe qué tipo de sesión de escritorio utiliza:

   ```sh
   echo $XDG_SESSION_TYPE
   ```

   Después instale la herramienta correspondiente:

   | Sesión    | Debian, Ubuntu, Mint          | Fedora                         |
   |-----------|-------------------------------|--------------------------------|
   | `x11`     | `sudo apt install xclip`      | `sudo dnf install xclip`       |
   | `wayland` | `sudo apt install wl-clipboard` | `sudo dnf install wl-clipboard` |

   `xsel` funciona igual de bien que `xclip`; basta con una de las dos.

2. **En el editor, use Ctrl+C, Ctrl+X y Ctrl+V.** Funcionan en todos los terminales probados hasta ahora.

3. **Si usa Ghostty**, añada estas líneas a `~/.config/ghostty/config` (o `config.ghostty`) y reinicie Ghostty:

   ```
   keybind = ctrl+insert=unbind
   keybind = shift+insert=unbind
   ```

Eso es todo lo que necesita la mayoría. El resto de la guía es el detalle que hay detrás. ¿Ejecuta Navigator en un
servidor por ssh? Consulte [En un servidor remoto por ssh](#en-un-servidor-remoto-por-ssh).

## Teclas

Las teclas dependen de dónde se encuentre en Navigator.

### En el editor (F4)

| Para                                       | Pulse                               |
|--------------------------------------------|-------------------------------------|
| Copiar                                     | **Ctrl+C**, Ctrl+Ins o Ctrl+Alt+C   |
| Cortar                                     | **Ctrl+X**, Shift+Del o Ctrl+Alt+X  |
| Pegar                                      | **Ctrl+V**, Shift+Ins o Ctrl+Alt+V  |
| Borrar el bloque marcado sin copiarlo      | Ctrl+Del                            |

Las cuatro están también al principio del menú **Editor** (en la barra de menús mientras hay un editor activo).

Copiar y Cortar actúan sobre el bloque marcado. Para marcar un bloque, mantenga pulsada Shift mientras mueve el
cursor, o arrastre con el ratón.

Hay tres juegos de teclas porque ninguno funciona en todas partes:

- **Ctrl+Ins / Shift+Del / Shift+Ins** son las teclas originales de DOS Navigator. Algunos terminales se reservan
  Ctrl+Ins y Shift+Ins (consulte [Notas sobre terminales](#notas-sobre-terminales)).
- **Ctrl+C / Ctrl+X / Ctrl+V** son las teclas que usan todos los demás programas.
- **Ctrl+Alt+C / Ctrl+Alt+X / Ctrl+Alt+V** son un juego de reserva, por si el terminal o el escritorio se quedan
  con los otros dos.

> **¿Viene de DOS Navigator?** Su editor usaba Ctrl+C, Ctrl+X y Ctrl+V para avanzar página, bajar el cursor y
> alternar entre inserción y sobrescritura (teclas de WordStar). Navigator las usa en cambio para el portapapeles.
> PgDn, Down e Ins siguen haciendo esas tareas. Las demás teclas de WordStar (Ctrl+K…, Ctrl+Q…, Ctrl+E, Ctrl+S,
> etc.) tampoco están asignadas de forma predeterminada; cargue `keybindings_wordstar.ini` desde Opciones >
> Configuración > Asignación de teclas > Cargar para recuperarlas, o `keybindings_dn151.ini` para tener también
> Ctrl+C/X/V de DN.

### En las líneas de entrada de los diálogos y en la línea de comandos

| Para   | Pulse                                                                                                         |
|--------|---------------------------------------------------------------------------------------------------------------|
| Copiar | Ctrl+Ins: copia la selección, o la línea entera si no hay nada seleccionado. Ctrl+C copia una selección.      |
| Cortar | Shift+Del                                                                                                     |
| Pegar  | Shift+Ins o Ctrl+V                                                                                            |

Para seleccionar texto en una línea, mantenga pulsada Shift y mueva el cursor, o arrastre con el ratón.

En la línea de comandos bajo los paneles, **Ctrl+E y Ctrl+X retroceden y avanzan por el historial de comandos**,
así que allí Ctrl+X no corta.

### En la consola (Ctrl+O)

Seleccione texto arrastrando con el ratón, o haga doble clic en una palabra. Después:

| Para   | Pulse                                                                           |
|--------|---------------------------------------------------------------------------------|
| Copiar | Ctrl+Ins, o Ctrl+C cuando no se está ejecutando ningún programa                 |
| Pegar  | La tecla de pegar del propio terminal (normalmente Ctrl+Shift+V), o un clic central |

Cuando se está ejecutando un programa en la consola, Ctrl+C va a ese programa (normalmente para detenerlo), como
cabe esperar. El texto que pegue también va al programa en ejecución.

### Otras formas de copiar

- **Calculadora**: el botón *Copiar* (Clásica) y *Calculadora > Copiar* (en todas las caras) ponen el resultado en
  el portapapeles.
- **Captura de pantalla** (Alt+Shift+Ins): mueva el área y ajuste su tamaño con las flechas y Shift+flechas, y
  pulse Enter para copiar esa parte de la pantalla como texto -- o trace el área arrastrando con el ratón; se copia
  al soltar. Esc o un clic derecho salen sin copiar.
- **Suma de columna** (Alt+Ins en el editor, con los bloques verticales activados): suma los números de la columna
  marcada y pone el total en el portapapeles.

## El ratón y la selección primaria

En Linux hay en realidad dos portapapeles:

- el **portapapeles**, que se llena con Copiar y se lee con Pegar;
- la **selección primaria**, que se llena con solo seleccionar texto y se pega con el botón central del ratón.

Navigator sigue la misma convención. Cuando arrastra sobre texto en el editor, la consola o una línea de entrada,
este pasa a ser la selección primaria, y un **clic central** pega la selección primaria. Un **doble clic**
selecciona una palabra.

Como Navigator usa el ratón por su cuenta, la selección con el ratón del propio terminal no está disponible mientras
Navigator se ejecuta. Para usarla de todos modos (para seleccionar texto a la manera del terminal, o para abrir su
menú del clic derecho), **mantenga pulsada Shift** al arrastrar o hacer clic. Funciona en la mayoría de los
terminales.

## El pegado del propio terminal

El terminal tiene su propia tecla de pegar, normalmente **Ctrl+Shift+V**, y un elemento Paste en su menú. Ese pegado
lo hace el terminal: escribe el contenido del portapapeles del escritorio en Navigator como si usted lo hubiera
tecleado. Funciona sean cuales sean los ajustes de Navigator y haya o no una herramienta de portapapeles instalada.

Por eso pegar texto copiado en otro programa puede funcionar bien mientras que copiar *desde* Navigator no: la
primera dirección es tarea del terminal; la segunda, de Navigator.

## El ajuste «Portapapeles del sistema»

**Opciones > Configuración > Sistema > Portapapeles del sistema**

- **Activado** (el valor predeterminado): Copiar pone el texto en el portapapeles del escritorio, de modo que otros
  programas pueden pegarlo, y Pegar lee el portapapeles del escritorio.
- **Desactivado**: Navigator mantiene un portapapeles privado propio, como hacía DOS Navigator. Nada de lo que copie
  sale de Navigator. El pegado del propio terminal (Ctrl+Shift+V) sigue trayendo lo que contenga el portapapeles
  del escritorio.

Navigator guarda siempre su propia copia de lo último que copió, sea cual sea este ajuste.

## Notas sobre terminales

Algunos terminales se quedan con ciertas teclas antes de que Navigator las vea, y se diferencian en si permiten o
no que un programa use el portapapeles.

| Terminal                                  | Se reserva                                    | Deja a Navigator usar el portapapeles | Qué hacer                                     |
|-------------------------------------------|-----------------------------------------------|---------------------------------------|-----------------------------------------------|
| **Ghostty**                               | Ctrl+Ins, Shift+Ins, Shift+PgUp/PgDn/Home/End | Copiar: sí. Pegar: pregunta antes     | Liberar las teclas (abajo)                    |
| **xfce4-terminal, GNOME Terminal, Tilix** | Ctrl+Ins, Shift+Ins (no se puede cambiar)     | No                                    | Instalar una herramienta de portapapeles; usar Ctrl+C/X/V |
| **PyCharm y otros terminales de JetBrains** | –                                           | No                                    | Instalar una herramienta de portapapeles      |

### Ghostty

De forma predeterminada Ghostty usa **Ctrl+Ins** para copiar su propia selección y **Shift+Ins** para pegar la
selección primaria, así que esas teclas nunca llegan a Navigator. También usa Shift+PgUp, Shift+PgDn, Shift+Home y
Shift+End para desplazarse, y el editor las necesita para marcar texto. Añada esto al archivo de configuración de
Ghostty y reinícielo (cierre todas las ventanas; no basta con una pestaña nueva):

```
keybind = ctrl+insert=unbind
keybind = shift+insert=unbind
keybind = shift+page_up=unbind
keybind = shift+page_down=unbind
keybind = shift+home=unbind
keybind = shift+end=unbind
```

En el propio Ghostty puede seguir copiando y pegando con Ctrl+Shift+C y Ctrl+Shift+V.

Ghostty pide permiso antes de que un programa pueda *leer* el portapapeles. Si no tiene instalada ninguna
herramienta de portapapeles, Navigator no espera su respuesta y pega en su lugar su propia última copia. Para que
Navigator lea el portapapeles sin preguntar, añada:

```
clipboard-read = allow
```

Para ver qué teclas asigna Ghostty, ejecute `ghostty +list-keybinds --default`.

### xfce4-terminal, GNOME Terminal, Tilix

Todos estos terminales se basan en la misma biblioteca (VTE), que gestiona por sí misma **Ctrl+Ins** (copiar) y
**Shift+Ins** (pegar la selección primaria). No hay ningún ajuste para devolver esas teclas, así que use en su lugar
**Ctrl+C / Ctrl+X / Ctrl+V** (o Ctrl+Alt+C / X / V).

Además ignoran las peticiones de un programa para usar el portapapeles, por lo que **hace falta una herramienta de
portapapeles** para copiar desde Navigator.

En **xfce4-terminal**, abra también *Edit > Preferences > Advanced* y active **Disable all menu access keys** y
**Disable menu shortcut key**. De lo contrario, el terminal abre sus propios menús con Alt+E, Alt+F, Alt+V, Alt+T,
Alt+B, Alt+H y F10, que Navigator utiliza. Esto no tiene nada que ver con el portapapeles, pero es lo siguiente con
lo que se encontraría.

### PyCharm y otros IDE de JetBrains

El terminal integrado ignora las peticiones de un programa para usar el portapapeles, así que instale una
herramienta de portapapeles. Con *Portapapeles del sistema* desactivado, copiar y pegar dentro de Navigator funciona
sin ella.

## Sin herramienta de portapapeles

Navigator sigue funcionando sin una herramienta de portapapeles instalada:

- Copiar y pegar **dentro de Navigator** funciona. Cuando no se puede leer el portapapeles del escritorio, Navigator
  pega su propia última copia. La primera vez que ocurre, un mensaje sugiere instalar una herramienta de
  portapapeles.
- Copiar **desde Navigator** a otros programas solo funciona si el terminal acepta la petición (Ghostty sí;
  xfce4-terminal, GNOME Terminal y PyCharm no).
- Pegar **en Navigator** desde otros programas funciona siempre con la tecla de pegar del propio terminal
  (Ctrl+Shift+V).

El inconveniente es que el Pegar de Navigator puede entonces pegar *lo último que copió en Navigator*, y no lo que
haya copiado después en otro programa.

## En un servidor remoto por ssh

Cuando ejecuta Navigator en otra máquina por ssh, Navigator se ejecuta *allí*, pero el portapapeles que quiere está
en *su* equipo. Una herramienta de portapapeles en el servidor no ayuda por sí sola: el servidor no tiene
escritorio, así que `xclip` no tiene allí dónde poner el texto. Hay tres formas de salvar la distancia, y puede usar
más de una.

**Copiar y pegar dentro de Navigator funciona siempre**, configure lo que configure. Cuando no se puede llegar al
portapapeles de su equipo, Navigator pega su propia última copia.

### Pegar hacia dentro: la tecla de pegar del terminal

El pegado del propio terminal (normalmente **Ctrl+Shift+V**, o su menú) escribe su portapapeles local en la sesión
ssh. No necesita configuración y es la forma más rápida de traer texto desde su equipo, ya que nada tiene que viajar
de vuelta para buscarlo. Las teclas de Pegar de Navigator solo hacen falta para el texto que copió dentro de
Navigator.

### Copiar hacia fuera: el terminal (OSC 52)

Navigator pide al terminal local que ponga el texto copiado en su portapapeles, mediante una función del terminal
llamada OSC 52. La petición viaja por la conexión ssh como cualquier otra salida, así que no necesita nada en el
servidor. Que funcione depende de su terminal **local**:

| Terminal                                  | Copiar hacia fuera                               |
|-------------------------------------------|--------------------------------------------------|
| Ghostty, WezTerm, foot                    | Funciona                                         |
| kitty                                     | Funciona (`clipboard_control` debe permitir `write-clipboard`, como hace de forma predeterminada) |
| Alacritty                                 | Funciona (`osc52` en `[terminal]` no debe ser `Disabled`) |
| xfce4-terminal, GNOME Terminal, Tilix     | No compatible; use el reenvío de X11 (abajo)     |
| PyCharm y otros terminales de JetBrains   | No compatible                                    |

Para probar el terminal sin Navigator, ejecute esto en el servidor y después pegue en su equipo:

```sh
printf '\e]52;c;%s\a' "$(printf hello | base64)"
```

Si llega `hello`, copiar desde Navigator también funciona. Si no, el terminal ignora OSC 52.

OSC 52 también puede *leer* el portapapeles, pero la mayoría de los terminales se niegan o preguntan antes, así que
para pegar hacia dentro use la tecla de pegar del terminal.

### En ambos sentidos: reenvío de X11

ssh puede llevar conexiones X11 desde el servidor de vuelta a su equipo. El servidor obtiene entonces un `DISPLAY`
que conduce a su escritorio, y la herramienta de portapapeles de Navigator en el servidor llega a **su**
portapapeles, para copiar y para pegar, sea cual sea la compatibilidad de su terminal.

Necesita:

- **En su equipo**: un servidor X. Cualquier escritorio X11 tiene uno; en Wayland, XWayland hace ese papel y comparte
  el portapapeles con los programas de Wayland.
- **En el servidor**: `xclip` (o `xsel`) y `xauth` (`sudo apt install xclip xauth`, o `sudo dnf install xclip
  xorg-x11-xauth`), y `X11Forwarding yes` en `/etc/ssh/sshd_config`, que la mayoría de las distribuciones ya
  establecen. Compruébelo con `sudo sshd -T | grep -i x11forwarding`.

Después conéctese con **`-Y`**:

```sh
ssh -Y user@server
```

La primera vez puede ver `/usr/bin/xauth: file /home/user/.Xauthority does not exist`. Es inofensivo: `xauth` crea
el archivo y el mensaje no vuelve a aparecer. Para comprobar que funciona:

```sh
echo $DISPLAY                            # something like localhost:10.0
echo hello | xclip -selection clipboard  # then paste on your computer
```

Inicie Navigator desde esa misma sesión, con *Portapapeles del sistema* activado. Para reenviar X11 cada vez que se
conecte a ese servidor, añada esto a `~/.ssh/config` en su equipo:

```
Host server
    ForwardX11 yes
    ForwardX11Trusted yes
```

Conviene saber:

- **Seguridad.** `-Y` confía su sesión X al servidor: un programa que se ejecute en él, o cualquiera con acceso root
  allí, puede leer sus pulsaciones de teclas, su pantalla y su portapapeles mientras esté conectado. Úselo solo con
  servidores de confianza. El simple `-X` restringe al servidor, pero esa restricción también puede impedir que
  `xclip` lea su portapapeles, así que pegar puede no funcionar.
- **Pegar tiene un pequeño retraso.** Cada pegado de Navigator inicia `xclip` en el servidor, que trae su
  portapapeles por la red. Unos cientos de milisegundos es normal a través de Internet. La tecla de pegar del
  terminal evita el viaje de ida y vuelta. Si traerlo tarda más de 2 segundos, Navigator desiste y pega su propia
  última copia.
- **Una copia puede desaparecer al desconectarse.** `xclip` sigue sirviendo el texto copiado desde el servidor, así
  que péguelo en algún lugar de su equipo antes de cerrar la sesión si lo necesita después.

### En tmux o screen

Dentro de **tmux**, deje que tmux transmita al terminal las peticiones de copia OSC 52 añadiendo esto a
`~/.tmux.conf`:

```
set -g set-clipboard on
```

El reenvío de X11 funciona en tmux siempre que la sesión de tmux se haya iniciado desde una sesión ssh con reenvío.
Una sesión creada antes, o vuelta a conectar desde una conexión nueva, conserva el `DISPLAY` antiguo. Ejecute allí
`export DISPLAY=...` con el valor nuevo, o inicie Navigator en una ventana nueva de tmux.

Si un terminal muestra basura al copiar, puede desactivar la vía del terminal iniciando Navigator con
`NAVKIT_CLIPBOARD=off nav`.

## Solución de problemas

**Copiar no hace nada, o el texto no llega a otros programas.**
No hay ninguna herramienta de portapapeles instalada y el terminal ignora la petición de Navigator. Instale `xclip`
o `wl-clipboard` (consulte [Inicio rápido](#inicio-rápido)).

**Pegar pega texto antiguo, no lo que acabo de copiar en otro programa.**
Navigator no pudo leer el portapapeles del escritorio y usó su propia última copia. Instale una herramienta de
portapapeles. En Ghostty también puede establecer `clipboard-read = allow`. Mientras tanto, use la tecla de pegar
del terminal (Ctrl+Shift+V).

**Shift+Ins pega algo distinto de Ctrl+V.**
El terminal capturó Shift+Ins y pegó la *selección primaria* (el último texto que resaltó en cualquier sitio) en
lugar del portapapeles. En Ghostty, libere la tecla como se indica más arriba. En xfce4-terminal y GNOME Terminal,
use Ctrl+V.

**Una tecla no hace nada en absoluto.**
Probablemente el terminal o el escritorio se reservan esa tecla. Desde una copia del código fuente de Navigator
puede ver qué llega realmente:

```sh
./venv/bin/python tools/keyprobe.py
```

Pulse la tecla. Si no se imprime nada, el terminal se la quedó. Pulse `q` dos veces para salir. Use otra de las
teclas indicadas más arriba, o asigne la suya propia (siguiente sección).

**Por ssh, el texto copiado nunca llega a mi equipo.**
El servidor no tiene escritorio y su terminal local ignora OSC 52. Use el reenvío de X11 (`ssh -Y`), o un terminal
compatible con OSC 52; consulte [En un servidor remoto por ssh](#en-un-servidor-remoto-por-ssh).

**Por ssh, pegar tarda un momento.**
Con el reenvío de X11, cada pegado trae su portapapeles por la red. Use la tecla de pegar del terminal
(Ctrl+Shift+V) para el texto de su equipo; no necesita el viaje de ida y vuelta.

**Funciona en un terminal y no en otro.**
Es lo esperado. Busque ese terminal en [Notas sobre terminales](#notas-sobre-terminales).

## Cambiar las teclas

Puede cambiar cualquier tecla en **Opciones > Configuración > Asignación de teclas**, o en
`~/.config/navigator/keybindings.ini`. Un comando puede tener varias teclas, separadas por comas:

```ini
clipboard_cut = shift+delete, ctrl+x, ctrl+alt+x
clipboard_copy = ctrl+insert, ctrl+c, ctrl+alt+c
clipboard_paste = shift+insert, ctrl+v, ctrl+alt+v
```

Una tecla solo puede pertenecer a un comando en un mismo lugar. Para dar Ctrl+C a otra cosa en el editor, quítesela
antes a `clipboard_copy`.

Navigator escribe el archivo con todos sus valores predeterminados la primera vez que se inicia, y respeta lo que
haya escrito en él. Si su archivo es anterior a un cambio en los valores predeterminados, conserva sus teclas
antiguas. Elija el comando en el cuadro de diálogo Asignación de teclas y pulse **Predeterm.** para tomar las nuevas.
