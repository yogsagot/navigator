# Copiar e pegar en Navigator

Copiar e pegar dentro dun programa de terminal é menos sinxelo do que parece. Navigator non ten xanela propia, así
que non pode falar directamente co portapapeis do escritorio como o fai un editor gráfico. Ten dúas vías para
chegar a el:

- **Unha pequena ferramenta de portapapeis** instalada no ordenador (`xclip` ou `xsel` en X11, `wl-clipboard` en
  Wayland). Navigator entrégalle o texto á ferramenta, e esta ponno no portapapeis. É a vía fiable.
- **O seu terminal.** Navigator pode pedirlle ao terminal que poña texto no portapapeis, ou que o lea de volta.
  Algúns terminais fano, outros pregúntanlle antes e outros ignoran a petición por completo.

Ademais, os terminais reservan algunhas teclas para si, así que unha tecla que copia nun terminal pode non chegar
nunca a Navigator noutro. Esta guía explica que funciona onde e como configurar as cousas para que todo funcione
sen problemas.

## Comezo rápido

1. **Instale unha ferramenta de portapapeis.** Descubra que tipo de sesión de escritorio está a usar:

   ```sh
   echo $XDG_SESSION_TYPE
   ```

   Despois instale a ferramenta correspondente:

   | Sesión    | Debian, Ubuntu, Mint          | Fedora                         |
   |-----------|-------------------------------|--------------------------------|
   | `x11`     | `sudo apt install xclip`      | `sudo dnf install xclip`       |
   | `wayland` | `sudo apt install wl-clipboard` | `sudo dnf install wl-clipboard` |

   `xsel` funciona tan ben como `xclip`; só precisa unha das dúas.

2. **No editor, use Ctrl+C, Ctrl+X e Ctrl+V.** Funcionan en todos os terminais probados ata agora.

3. **Se usa Ghostty**, engada estas liñas a `~/.config/ghostty/config` (ou `config.ghostty`) e reinicie Ghostty:

   ```
   keybind = ctrl+insert=unbind
   keybind = shift+insert=unbind
   ```

Iso é todo o que a maioría da xente precisa. O resto desta guía é o detalle que hai detrás. Executa Navigator nun
servidor por ssh? Vexa [Nun servidor remoto por ssh](#nun-servidor-remoto-por-ssh).

## Teclas

As teclas dependen de onde estea en Navigator.

### No editor (F4)

| Para                                       | Prema                               |
|--------------------------------------------|-------------------------------------|
| Copiar                                     | **Ctrl+C**, Ctrl+Ins ou Ctrl+Alt+C  |
| Cortar                                     | **Ctrl+X**, Shift+Del ou Ctrl+Alt+X |
| Pegar                                      | **Ctrl+V**, Shift+Ins ou Ctrl+Alt+V |
| Eliminar o bloque marcado sen copialo      | Ctrl+Del                            |

As catro tamén están na parte superior do menú **Editor** (na barra de menú mentres hai un editor activo).

Copiar e Cortar actúan sobre o bloque marcado. Para marcar un bloque, manteña premida Shift mentres move o cursor, ou
arrastre co rato.

Hai tres xogos de teclas porque ningún funciona en todas partes:

- **Ctrl+Ins / Shift+Del / Shift+Ins** son as teclas orixinais de DOS Navigator. Algúns terminais reservan para si
  Ctrl+Ins e Shift+Ins (vexa [Notas sobre terminais](#notas-sobre-terminais)).
- **Ctrl+C / Ctrl+X / Ctrl+V** son as teclas que usan todos os demais programas.
- **Ctrl+Alt+C / Ctrl+Alt+X / Ctrl+Alt+V** son un xogo de reserva, por se o terminal ou o escritorio quedan cos
  outros dous.

> **Vén de DOS Navigator?** O seu editor usaba Ctrl+C, Ctrl+X e Ctrl+V para Página abaixo, cursor abaixo e o
> cambio entre inserir e sobrescribir (teclas de WordStar). Navigator úsaas para o portapapeis. PgDn, Down e Ins
> seguen facendo eses traballos. Tampouco están asignadas por defecto as outras teclas de WordStar (Ctrl+K…, Ctrl+Q…,
> Ctrl+E, Ctrl+S e así por diante); cargue `keybindings_wordstar.ini` desde Opcións > Configuración > Atallos de
> teclado > Cargar para recuperalas, ou `keybindings_dn151.ini` para ter tamén Ctrl+C/X/V de DN.

### Nas liñas de entrada dos diálogos e na liña de ordes

| Para   | Prema                                                                                                  |
|--------|--------------------------------------------------------------------------------------------------------|
| Copiar | Ctrl+Ins: copia a selección, ou a liña enteira se non hai nada seleccionado. Ctrl+C copia unha selección. |
| Cortar | Shift+Del                                                                                              |
| Pegar  | Shift+Ins ou Ctrl+V                                                                                    |

Para seleccionar texto nunha liña, manteña premida Shift mentres move o cursor, ou arrastre co rato.

Na liña de ordes debaixo dos paneis, **Ctrl+E e Ctrl+X van atrás e adiante polo historial de ordes**, así que Ctrl+X
non corta alí.

### Na consola (Ctrl+O)

Seleccione texto arrastrando co rato, ou faga dobre clic nunha palabra. Despois:

| Para   | Prema                                                                          |
|--------|--------------------------------------------------------------------------------|
| Copiar | Ctrl+Ins, ou Ctrl+C cando non se executa ningún programa                       |
| Pegar  | A tecla de pegar do propio terminal (normalmente Ctrl+Shift+V), ou un clic central |

Cando hai un programa en execución na consola, Ctrl+C vai para ese programa (normalmente para detelo), como é de
esperar. O texto que pegue vai tamén ao programa en execución.

### Outras formas de copiar

- **Calculadora**: o botón *Copiar* (Classic) e *Calculadora > Copiar* (todas as caras) poñen o resultado no
  portapapeis.
- **Captura de pantalla** (Alt+Shift+Ins): mova e redimensione a área coas frechas e Shift+frechas, e prema Enter
  para copiar esa parte da pantalla como texto -- ou debuxe a área co rato, e cópiase ao soltar. Esc ou un clic
  dereito sae sen copiar.
- **Suma de columna** (Alt+Ins no editor, con bloques verticais activados): suma os números da columna marcada e
  pon o total no portapapeis.

## O rato e a selección primaria

En Linux hai realmente dous portapapeis:

- o **portapapeis**, que enche Copiar e le Pegar;
- a **selección primaria**, que se enche simplemente seleccionando texto e se pega co botón central do rato.

Navigator segue a mesma convención. Cando arrastra sobre texto no editor, na consola ou nunha liña de entrada, pasa
a ser a selección primaria, e un **clic central** pega a selección primaria. Un **dobre clic** selecciona unha
palabra.

Como Navigator usa el mesmo o rato, a selección co rato do propio terminal queda fóra de alcance mentres Navigator
se executa. Para usala igualmente (para seleccionar texto á maneira do terminal, ou para acceder ao seu menú do
botón dereito), **manteña premida Shift** ao arrastrar ou facer clic. Isto funciona na maioría dos terminais.

## A función de pegar do propio terminal

O terminal ten a súa propia tecla de pegar, normalmente **Ctrl+Shift+V**, e un elemento Pegar no seu menú. Ese
pegado faino o terminal: escribe o portapapeis do escritorio en Navigator como se o teclease vostede. Funciona sexa
cal for a configuración de Navigator e haxa ou non unha ferramenta de portapapeis instalada.

Por iso pegar texto copiado noutro programa pode funcionar ben mentres que copiar *desde* Navigator non: a primeira
dirección é traballo do terminal, a segunda é de Navigator.

## A opción «Usar o portapapeis do sistema»

**Opcións > Configuración > Configuración do sistema > Usar o portapapeis do sistema**

- **Activada** (a predeterminada): Copiar pon o texto no portapapeis do escritorio, para que outros programas o
  poidan pegar, e Pegar le o portapapeis do escritorio.
- **Desactivada**: Navigator garda un portapapeis privado propio, como facía DOS Navigator. Nada do que copie sae de
  Navigator. A tecla de pegar do propio terminal (Ctrl+Shift+V) segue traendo o que conteña o portapapeis do
  escritorio.

Navigator garda sempre unha copia propia do último que copiou, estea como estea esta opción.

## Notas sobre terminais

Algúns terminais reservan teclas para si antes de que Navigator as vexa, e difiren en se deixan que un programa use o
portapapeis.

| Terminal                                  | Resérvase para si                             | Deixa que Navigator use o portapapeis | Que facer                                   |
|-------------------------------------------|-----------------------------------------------|----------------------------------|------------------------------------------|
| **Ghostty**                               | Ctrl+Ins, Shift+Ins, Shift+PgUp/PgDn/Home/End | Copiar: si. Pegar: pregúntalle antes | Desasignar as teclas (abaixo)            |
| **xfce4-terminal, GNOME Terminal, Tilix** | Ctrl+Ins, Shift+Ins (non se pode cambiar)     | Non                              | Instalar unha ferramenta de portapapeis; usar Ctrl+C/X/V |
| **PyCharm e outros terminais de JetBrains** | –                                           | Non                              | Instalar unha ferramenta de portapapeis  |

### Ghostty

Por defecto Ghostty usa **Ctrl+Ins** para copiar a súa propia selección e **Shift+Ins** para pegar a selección
primaria, así que esas teclas non chegan nunca a Navigator. Usa tamén Shift+PgUp, Shift+PgDn, Shift+Home e Shift+End
para desprazar, e o editor necesítaas para marcar texto. Engada isto ao ficheiro de configuración de Ghostty e
reinicie Ghostty (peche todas as xanelas; unha lapela nova non abonda):

```
keybind = ctrl+insert=unbind
keybind = shift+insert=unbind
keybind = shift+page_up=unbind
keybind = shift+page_down=unbind
keybind = shift+home=unbind
keybind = shift+end=unbind
```

Aínda pode copiar e pegar no propio Ghostty con Ctrl+Shift+C e Ctrl+Shift+V.

Ghostty pide permiso antes de que un programa poida *ler* o portapapeis. Se non ten instalada ningunha ferramenta de
portapapeis, Navigator non agarda a súa resposta e pega a súa propia última copia. Para que Navigator poida ler o
portapapeis sen preguntar, engada:

```
clipboard-read = allow
```

Para ver que teclas asigna Ghostty, execute `ghostty +list-keybinds --default`.

### xfce4-terminal, GNOME Terminal, Tilix

Estes terminais están todos construídos sobre a mesma biblioteca (VTE), que xestiona por si mesma **Ctrl+Ins**
(copiar) e **Shift+Ins** (pegar a selección primaria). Non hai ningunha opción para devolver esas teclas, así que
use **Ctrl+C / Ctrl+X / Ctrl+V** (ou Ctrl+Alt+C / X / V) no seu lugar.

Tamén ignoran as peticións dun programa de usar o portapapeis, así que **é necesaria unha ferramenta de
portapapeis** para copiar desde Navigator.

En **xfce4-terminal**, abra tamén *Edit > Preferences > Advanced* e active **Disable all menu access keys** e
**Disable menu shortcut key**. Se non, o terminal abre os seus propios menús con Alt+E, Alt+F, Alt+V, Alt+T, Alt+B,
Alt+H e F10, que Navigator usa. Isto non ten nada que ver co portapapeis, pero é o seguinte co que toparía.

### PyCharm e outros IDE de JetBrains

O terminal integrado ignora as peticións dun programa de usar o portapapeis, así que instale unha ferramenta de
portapapeis. Coa opción *Usar o portapapeis do sistema* desactivada, copiar e pegar dentro de Navigator funciona sen
ela.

## Sen unha ferramenta de portapapeis

Navigator segue funcionando sen unha ferramenta de portapapeis instalada:

- Copiar e pegar **dentro de Navigator** funcionan. Cando non se pode ler o portapapeis do escritorio, Navigator pega
  a súa propia última copia. A primeira vez que isto ocorre, unha mensaxe suxire instalar unha ferramenta de
  portapapeis.
- Copiar **desde Navigator** a outros programas só funciona se o terminal acepta a petición (Ghostty si;
  xfce4-terminal, GNOME Terminal e PyCharm non).
- Pegar **en Navigator** desde outros programas funciona sempre coa tecla de pegar do propio terminal (Ctrl+Shift+V).

O inconveniente é que Pegar de Navigator pode pegar entón o que *copiou por última vez en Navigator*, non o que
copiou despois noutro programa.

## Nun servidor remoto por ssh

Cando executa Navigator noutra máquina por ssh, Navigator execútase *alí*, pero o portapapeis que quere está no *seu*
ordenador. Unha ferramenta de portapapeis no servidor non pode axudar por si soa: o servidor non ten escritorio, así
que `xclip` alí non ten onde poñer o texto. Hai tres formas de salvar a distancia, e pode usar máis dunha.

**Copiar e pegar dentro de Navigator funciona sempre**, sexa o que sexa o que configure. Cando non se pode alcanzar o
portapapeis do seu ordenador, Navigator pega a súa propia última copia.

### Pegar en Navigator: a tecla de pegar do terminal

A tecla de pegar do propio terminal (normalmente **Ctrl+Shift+V**, ou o seu menú) escribe o portapapeis local na
sesión ssh. Non precisa ningunha configuración e é a forma máis rápida de traer texto do seu ordenador, porque nada
ten que viaxar de volta para buscalo. As teclas de pegar de Navigator só fan falta para o texto que copiou dentro de
Navigator.

### Copiar desde Navigator: o terminal (OSC 52)

Navigator pídelle ao terminal local que poña o texto copiado no seu portapapeis, mediante unha función do terminal
chamada OSC 52. A petición viaxa pola conexión ssh como calquera outra saída, así que non precisa nada no servidor.
Que funcione depende do seu terminal **local**:

| Terminal                                  | Copiar desde Navigator                           |
|-------------------------------------------|--------------------------------------------------|
| Ghostty, WezTerm, foot                    | Funciona                                         |
| kitty                                     | Funciona (`clipboard_control` debe permitir `write-clipboard`, como fai por defecto) |
| Alacritty                                 | Funciona (`osc52` en `[terminal]` non debe ser `Disabled`) |
| xfce4-terminal, GNOME Terminal, Tilix     | Non o admiten; use o reenvío de X11 (abaixo)     |
| PyCharm e outros terminais de JetBrains   | Non o admiten                                    |

Para probar o seu terminal sen Navigator, execute isto no servidor e despois pegue no seu ordenador:

```sh
printf '\e]52;c;%s\a' "$(printf hello | base64)"
```

Se `hello` chega, copiar desde Navigator tamén funciona. Se non, o seu terminal ignora OSC 52.

OSC 52 tamén pode *ler* o portapapeis, pero a maioría dos terminais négano ou preguntan antes, así que para pegar en
Navigator use a tecla de pegar do terminal.

### Nos dous sentidos: reenvío de X11

ssh pode levar conexións X11 desde o servidor ata o seu ordenador. O servidor obtén entón un `DISPLAY` que leva ao
seu escritorio, e a ferramenta de portapapeis de Navigator no servidor alcanza o **seu** portapapeis, para copiar e
para pegar, sexa o que sexa o que admita o seu terminal.

Necesita:

- **No seu ordenador**: un servidor X. Calquera escritorio X11 ten un; en Wayland, XWayland cumpre a función e
  comparte o portapapeis cos programas de Wayland.
- **No servidor**: `xclip` (ou `xsel`) e `xauth` (`sudo apt install xclip xauth`, ou `sudo dnf install xclip
  xorg-x11-xauth`), e `X11Forwarding yes` en `/etc/ssh/sshd_config`, que a maioría das distribucións xa fixan.
  Comprobe con `sudo sshd -T | grep -i x11forwarding`.

Despois conéctese con **`-Y`**:

```sh
ssh -Y user@server
```

A primeira vez, pode ver `/usr/bin/xauth: file /home/user/.Xauthority does not exist`. É inofensivo: `xauth` crea o
ficheiro e a mensaxe non volve. Para comprobar que funciona:

```sh
echo $DISPLAY                            # something like localhost:10.0
echo hello | xclip -selection clipboard  # then paste on your computer
```

Inicie Navigator desde esa mesma sesión, coa opción *Usar o portapapeis do sistema* activada. Para reenviar X11 cada
vez que se conecte a ese servidor, engada isto a `~/.ssh/config` no seu ordenador:

```
Host server
    ForwardX11 yes
    ForwardX11Trusted yes
```

Cousas que debe saber:

- **Seguridade.** `-Y` dálle ao servidor a confianza da súa sesión X: un programa nel, ou calquera con root alí, pode
  ler as súas pulsacións de teclas, a súa pantalla e o seu portapapeis mentres estea conectado. Úseo só con
  servidores nos que confíe. `-X` simple restrinxe o servidor, pero a restrición tamén pode impedir que `xclip` lea o
  seu portapapeis, así que pegar pode non funcionar.
- **Pegar ten un pequeno atraso.** Cada pegado de Navigator inicia `xclip` no servidor, que busca o seu portapapeis
  pola rede. Uns centos de milisegundos son normais por internet. A tecla de pegar do terminal evita a viaxe de ida e
  volta. Se a busca tarda máis de 2 segundos, Navigator desiste e pega a súa propia última copia.
- **Unha copia pode desaparecer ao desconectar.** `xclip` segue servindo o texto copiado desde o servidor, así que
  pégueo nalgún sitio do seu ordenador antes de saír se o precisa despois.

### En tmux ou screen

Dentro de **tmux**, deixe que tmux pase as peticións de copia OSC 52 ao seu terminal engadindo isto a
`~/.tmux.conf`:

```
set -g set-clipboard on
```

O reenvío de X11 funciona en tmux sempre que a sesión de tmux se iniciase desde unha sesión ssh con reenvío. Unha
sesión creada antes, ou reconectada desde unha conexión nova, conserva o `DISPLAY` antigo. Execute alí
`export DISPLAY=...` co valor novo, ou inicie Navigator nunha xanela nova de tmux.

Se un terminal imprime lixo ao copiar, pode desactivar a vía do terminal iniciando Navigator con
`NAVKIT_CLIPBOARD=off nav`.

## Resolución de problemas

**Copiar non fai nada, ou o texto non chega a outros programas.**
Non hai ningunha ferramenta de portapapeis instalada, e o seu terminal ignora a petición de Navigator. Instale `xclip`
ou `wl-clipboard` (vexa [Comezo rápido](#comezo-rápido)).

**Pegar pega texto antigo, non o que acabo de copiar noutro programa.**
Navigator non puido ler o portapapeis do escritorio e usou a súa propia última copia. Instale unha ferramenta de
portapapeis. En Ghostty tamén pode fixar `clipboard-read = allow`. Mentres tanto, use a tecla de pegar do terminal
(Ctrl+Shift+V).

**Shift+Ins pega algo distinto de Ctrl+V.**
O seu terminal colleu Shift+Ins e pegou a *selección primaria* (o último texto que realzou en calquera sitio) en vez
do portapapeis. En Ghostty, desasígnea como se amosou arriba. En xfce4-terminal e GNOME Terminal, use Ctrl+V.

**Unha tecla non fai nada.**
O seu terminal ou escritorio probablemente reserva esa tecla. Desde unha copia do código fonte de Navigator pode ver
o que chega realmente:

```sh
./venv/bin/python tools/keyprobe.py
```

Prema a tecla. Se non se imprime nada, o terminal quedou con ela. Prema `q` dúas veces para saír. Use outra das teclas
listadas arriba, ou asigne a súa propia (sección seguinte).

**Por ssh, o texto copiado nunca chega ao meu ordenador.**
O servidor non ten escritorio, e o seu terminal local ignora OSC 52. Use o reenvío de X11 (`ssh -Y`), ou un terminal
que admita OSC 52; vexa [Nun servidor remoto por ssh](#nun-servidor-remoto-por-ssh).

**Por ssh, pegar tarda un momento.**
Co reenvío de X11, cada pegado busca o seu portapapeis pola rede. Use a tecla de pegar do terminal (Ctrl+Shift+V) para
o texto do seu ordenador; non precisa a viaxe de ida e volta.

**Funciona nun terminal e noutro non.**
É o esperable. Consulte ese terminal en [Notas sobre terminais](#notas-sobre-terminais).

## Cambiar as teclas

Cada tecla pode cambiala en **Opcións > Configuración > Atallos de teclado**, ou en
`~/.config/navigator/keybindings.ini`. Unha orde pode ter varias teclas, separadas por comas:

```ini
clipboard_cut = shift+delete, ctrl+x, ctrl+alt+x
clipboard_copy = ctrl+insert, ctrl+c, ctrl+alt+c
clipboard_paste = shift+insert, ctrl+v, ctrl+alt+v
```

Unha tecla só pode pertencer a unha orde no mesmo lugar. Para darlle Ctrl+C a outra cousa no editor, quíteselle antes
a `clipboard_copy`.

Navigator escribe o ficheiro con todos os seus valores predeterminados cando se inicia por primeira vez, e conserva o
que hai escrito nel. Se o seu ficheiro é máis antigo que un cambio dos valores predeterminados, conserva as súas
teclas antigas. Escolla a orde no diálogo Atallos de teclado e prema **Predeterm.** para tomar as novas.
