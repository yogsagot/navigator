# Copiar i enganxar al Navigator

Copiar i enganxar dins d'un programa de terminal és menys senzill del que sembla. El Navigator no té finestra pròpia, de
manera que no pot parlar directament amb el porta-retalls de l'escriptori com ho fa un editor gràfic. Hi ha dues maneres
d'arribar-hi:

- **Una petita eina de porta-retalls** instal·lada a l'ordinador (`xclip` o `xsel` a X11, `wl-clipboard` a Wayland).
  El Navigator lliura el text a l'eina, i l'eina el posa al porta-retalls. Aquesta és la via fiable.
- **El vostre terminal.** El Navigator pot demanar al terminal que posi text al porta-retalls, o que el torni a llegir.
  Alguns terminals ho fan, alguns us ho pregunten abans i alguns ignoren la petició del tot.

A més, els terminals es reserven algunes tecles, de manera que una tecla que copia en un terminal pot no arribar mai al
Navigator en un altre. Aquesta guia explica què funciona on, i com configurar les coses perquè tot funcioni sense més.

## Inici ràpid

1. **Instal·leu una eina de porta-retalls.** Esbrineu quin tipus de sessió d'escriptori feu servir:

   ```sh
   echo $XDG_SESSION_TYPE
   ```

   Després instal·leu l'eina corresponent:

   | Sessió    | Debian, Ubuntu, Mint          | Fedora                         |
   |-----------|-------------------------------|--------------------------------|
   | `x11`     | `sudo apt install xclip`      | `sudo dnf install xclip`       |
   | `wayland` | `sudo apt install wl-clipboard` | `sudo dnf install wl-clipboard` |

   `xsel` funciona igual que `xclip`; només us cal una de les dues.

2. **A l'editor, feu servir Ctrl+C, Ctrl+X i Ctrl+V.** Funcionen en tots els terminals provats fins ara.

3. **Si feu servir Ghostty**, afegiu aquestes línies a `~/.config/ghostty/config` (o `config.ghostty`) i reinicieu el
   Ghostty:

   ```
   keybind = ctrl+insert=unbind
   keybind = shift+insert=unbind
   ```

Això és tot el que la majoria de la gent necessita. La resta de la guia és el detall que hi ha al darrere. Executeu el
Navigator en un servidor per ssh? Vegeu [En un servidor remot per ssh](#en-un-servidor-remot-per-ssh).

## Tecles

Les tecles depenen d'on sou al Navigator.

### A l'editor (F4)

| Per a                                      | Premeu                              |
|--------------------------------------------|-------------------------------------|
| Copiar                                     | **Ctrl+C**, Ctrl+Ins o Ctrl+Alt+C   |
| Retallar                                   | **Ctrl+X**, Shift+Del o Ctrl+Alt+X  |
| Enganxar                                   | **Ctrl+V**, Shift+Ins o Ctrl+Alt+V  |
| Suprimir el bloc marcat sense copiar-lo    | Ctrl+Del                            |

Les quatre ordres també són a dalt del menú **Editor** (a la barra de menús mentre hi ha un editor actiu).

Copiar i Retallar actuen sobre el bloc marcat. Per marcar un bloc, mantingueu premut Shift mentre moveu el cursor, o
arrossegueu amb el ratolí.

Hi ha tres jocs de tecles perquè cap joc únic funciona a tot arreu:

- **Ctrl+Ins / Shift+Del / Shift+Ins** són les tecles originals del DOS Navigator. Alguns terminals es reserven Ctrl+Ins
  i Shift+Ins (vegeu [Notes sobre els terminals](#notes-sobre-els-terminals)).
- **Ctrl+C / Ctrl+X / Ctrl+V** són les tecles que fan servir tots els altres programes.
- **Ctrl+Alt+C / Ctrl+Alt+X / Ctrl+Alt+V** són un joc de reserva, per si el terminal o l'escriptori s'apropien els altres
  dos.

> **Veniu del DOS Navigator?** El seu editor feia servir Ctrl+C, Ctrl+X i Ctrl+V per a Av Pàg, cursor avall i
> l'alternança entre inserció i sobreescriptura (tecles de WordStar). El Navigator les fa servir per al porta-retalls.
> PgDn, Down i Ins continuen fent aquestes tasques. Les altres tecles de WordStar (Ctrl+K…, Ctrl+Q…, Ctrl+E, Ctrl+S i
> així successivament) tampoc no estan assignades per defecte; carregueu `keybindings_wordstar.ini` des d'Opcions >
> Configuració > Dreceres de teclat > Carrega per recuperar-les, o `keybindings_dn151.ini` per tenir també els
> Ctrl+C/X/V del DN.

### A les línies d'entrada dels diàlegs i a la línia d'ordres

| Per a     | Premeu                                                                                               |
|-----------|------------------------------------------------------------------------------------------------------|
| Copiar    | Ctrl+Ins: copia la selecció, o tota la línia si no hi ha res seleccionat. Ctrl+C copia una selecció. |
| Retallar  | Shift+Del                                                                                            |
| Enganxar  | Shift+Ins o Ctrl+V                                                                                   |

Per seleccionar text en una línia, mantingueu premut Shift i moveu el cursor, o arrossegueu amb el ratolí.

A la línia d'ordres sota els plafons, **Ctrl+E i Ctrl+X van enrere i endavant per l'historial d'ordres**, de manera que
Ctrl+X no retalla allà.

### A la consola (Ctrl+O)

Seleccioneu text arrossegant amb el ratolí, o feu doble clic en una paraula. Després:

| Per a     | Premeu                                                                           |
|-----------|----------------------------------------------------------------------------------|
| Copiar    | Ctrl+Ins, o Ctrl+C quan no hi ha cap programa en execució                        |
| Enganxar  | La tecla d'enganxar del vostre terminal (normalment Ctrl+Shift+V), o un clic del mig |

Quan hi ha un programa en execució a la consola, Ctrl+C va a aquest programa (normalment per aturar-lo), com és d'esperar.
El text que enganxeu també va al programa en execució.

### Altres maneres de copiar

- **Calculadora**: el botó *Copia* (Classic) i *Calculadora > Copia* (totes les cares) posen el resultat al porta-retalls.
- **Captura de pantalla** (Alt+Shift+Ins): moveu i redimensioneu l'àrea amb les fletxes i Shift+fletxes, i premeu Enter
  per copiar aquesta part de la pantalla com a text -- o arrossegueu l'àrea amb el ratolí, i es copia en deixar anar el
  botó. Esc o un clic dret surt sense copiar.
- **Suma de columna** (Alt+Ins a l'editor, amb els blocs verticals activats): suma els números de la columna marcada i
  posa el total al porta-retalls.

## El ratolí i la selecció primària

A Linux hi ha realment dos porta-retalls:

- el **porta-retalls**, que s'omple amb Copia i es llegeix amb Enganxa;
- la **selecció primària**, que s'omple només seleccionant text i s'enganxa amb el botó del mig del ratolí.

El Navigator segueix la mateixa convenció. Quan arrossegueu sobre text a l'editor, a la consola o en una línia d'entrada,
passa a ser la selecció primària, i un **clic del mig** enganxa la selecció primària. Un **doble clic** selecciona una
paraula.

Com que el Navigator fa servir el ratolí per si mateix, la selecció amb ratolí del vostre terminal queda fora d'abast
mentre el Navigator s'executa. Per fer-la servir igualment (per seleccionar text a la manera del terminal, o per arribar
al seu menú del botó dret), **mantingueu premut Shift** mentre arrossegueu o feu clic. Això funciona en la majoria de
terminals.

## L'enganxada pròpia del terminal

El vostre terminal té la seva pròpia tecla d'enganxar, normalment **Ctrl+Shift+V**, i un element Enganxa al seu menú.
Aquesta enganxada la fa el terminal: escriu el porta-retalls de l'escriptori dins del Navigator com si ho haguéssiu
teclejat. Funciona sigui quina sigui la configuració del Navigator i tant si hi ha una eina de porta-retalls instal·lada
com si no.

Per això enganxar text copiat en un altre programa pot funcionar bé mentre que copiar *des del* Navigator no: la primera
direcció és feina del terminal, la segona és feina del Navigator.

## El paràmetre «Usa el porta-retalls del sistema»

**Opcions > Configuració > Configuració del sistema > Usa el porta-retalls del sistema**

- **Activat** (per defecte): Copia posa el text al porta-retalls de l'escriptori, de manera que altres programes poden
  enganxar-lo, i Enganxa llegeix el porta-retalls de l'escriptori.
- **Desactivat**: el Navigator té un porta-retalls privat propi, com el DOS Navigator. Res del que copieu surt del
  Navigator. L'enganxada pròpia del terminal (Ctrl+Shift+V) continua portant el que tingui el porta-retalls de
  l'escriptori.

El Navigator conserva sempre la seva pròpia còpia de l'última cosa que heu copiat, tant si això està activat com si no.

## Notes sobre els terminals

Alguns terminals es reserven tecles abans que el Navigator les vegi, i difereixen en si deixen que un programa faci servir
el porta-retalls.

| Terminal                                  | Es reserva                                    | Deixa que el Navigator faci servir el porta-retalls | Què cal fer                              |
|-------------------------------------------|-----------------------------------------------|----------------------------------|------------------------------------------|
| **Ghostty**                               | Ctrl+Ins, Shift+Ins, Shift+PgUp/PgDn/Home/End | Copiar: sí. Enganxar: us ho pregunta abans | Deslligueu les tecles (vegeu avall)      |
| **xfce4-terminal, GNOME Terminal, Tilix** | Ctrl+Ins, Shift+Ins (no es pot canviar)       | No                               | Instal·leu una eina de porta-retalls; feu servir Ctrl+C/X/V |
| **PyCharm i altres terminals de JetBrains** | –                                           | No                               | Instal·leu una eina de porta-retalls     |

### Ghostty

Per defecte el Ghostty fa servir **Ctrl+Ins** per copiar la seva pròpia selecció i **Shift+Ins** per enganxar la selecció
primària, de manera que aquestes tecles no arriben mai al Navigator. També fa servir Shift+PgUp, Shift+PgDn, Shift+Home i
Shift+End per desplaçar, i l'editor les necessita per marcar text. Afegiu això al fitxer de configuració del Ghostty i
reinicieu-lo (tanqueu totes les finestres; una pestanya nova no n'hi ha prou):

```
keybind = ctrl+insert=unbind
keybind = shift+insert=unbind
keybind = shift+page_up=unbind
keybind = shift+page_down=unbind
keybind = shift+home=unbind
keybind = shift+end=unbind
```

Encara podeu copiar i enganxar al Ghostty mateix amb Ctrl+Shift+C i Ctrl+Shift+V.

El Ghostty demana permís abans que un programa pugui *llegir* el porta-retalls. Si no teniu cap eina de porta-retalls
instal·lada, el Navigator no espera la vostra resposta i enganxa la seva pròpia darrera còpia. Per deixar que el Navigator
llegeixi el porta-retalls sense preguntar, afegiu:

```
clipboard-read = allow
```

Per veure quines tecles té assignades el Ghostty, executeu `ghostty +list-keybinds --default`.

### xfce4-terminal, GNOME Terminal, Tilix

Aquests terminals estan tots construïts sobre la mateixa biblioteca (VTE), que gestiona ella mateixa **Ctrl+Ins** (copiar)
i **Shift+Ins** (enganxar la selecció primària). No hi ha cap paràmetre per tornar aquestes tecles, de manera que feu
servir **Ctrl+C / Ctrl+X / Ctrl+V** (o Ctrl+Alt+C / X / V) en lloc seu.

També ignoren les peticions d'un programa d'usar el porta-retalls, de manera que **cal una eina de porta-retalls** per
copiar des del Navigator.

A l'**xfce4-terminal**, obriu també *Edit > Preferences > Advanced* i activeu **Disable all menu access keys** i
**Disable menu shortcut key**. Si no, el terminal obre els seus propis menús amb Alt+E, Alt+F, Alt+V, Alt+T, Alt+B, Alt+H
i F10, que el Navigator fa servir. Això no té res a veure amb el porta-retalls, però és el següent problema amb què us
trobaríeu.

### PyCharm i altres IDE de JetBrains

El terminal integrat ignora les peticions d'un programa d'usar el porta-retalls, de manera que instal·leu una eina de
porta-retalls. Amb *Usa el porta-retalls del sistema* desactivat, copiar i enganxar dins del Navigator funciona sense
cap.

## Sense una eina de porta-retalls

El Navigator continua funcionant sense cap eina de porta-retalls instal·lada:

- Copiar i enganxar **dins del Navigator** funcionen. Quan no es pot llegir el porta-retalls de l'escriptori, el Navigator
  enganxa la seva pròpia darrera còpia. La primera vegada que passa, un missatge suggereix instal·lar una eina de
  porta-retalls.
- Copiar **des del Navigator** cap a altres programes només funciona si el terminal accepta la petició (el Ghostty ho fa;
  l'xfce4-terminal, el GNOME Terminal i el PyCharm no).
- Enganxar **al Navigator** des d'altres programes sempre funciona amb la tecla d'enganxar del terminal (Ctrl+Shift+V).

L'inconvenient és que l'Enganxa del Navigator pot enganxar llavors el que *vau copiar per últim al Navigator*, no el que
heu copiat en un altre programa després.

## En un servidor remot per ssh

Quan executeu el Navigator en una altra màquina per ssh, el Navigator s'executa *allà*, però el porta-retalls que voleu és
a *el vostre* ordinador. Una eina de porta-retalls al servidor no pot ajudar per si sola: el servidor no té escriptori, de
manera que `xclip` allà no té on posar el text. Hi ha tres maneres de salvar la distància, i en podeu fer servir més
d'una.

**Copiar i enganxar dins del Navigator funciona sempre**, sigui quina sigui la configuració. Quan no es pot arribar al
porta-retalls del vostre ordinador, el Navigator enganxa la seva pròpia darrera còpia.

### Enganxar des de fora: la tecla d'enganxar del terminal

L'enganxada pròpia del terminal (normalment **Ctrl+Shift+V**, o el seu menú) escriu el porta-retalls local dins de la
sessió ssh. No cal cap configuració i és la manera més ràpida de portar text des del vostre ordinador, ja que no cal que
res viatgi enrere a buscar-lo. Les tecles d'enganxar del Navigator només calen per al text que heu copiat dins del
Navigator.

### Copiar cap a fora: el terminal (OSC 52)

El Navigator demana al terminal local que posi el text copiat al porta-retalls, amb una funció dels terminals anomenada
OSC 52. La petició viatja per la connexió ssh com qualsevol altra sortida, de manera que no cal res al servidor. Que
funcioni depèn del vostre terminal **local**:

| Terminal                                  | Copiar cap a fora                                |
|-------------------------------------------|--------------------------------------------------|
| Ghostty, WezTerm, foot                    | Funciona                                         |
| kitty                                     | Funciona (`clipboard_control` ha de permetre `write-clipboard`, com fa per defecte) |
| Alacritty                                 | Funciona (`osc52` a `[terminal]` no ha de ser `Disabled`) |
| xfce4-terminal, GNOME Terminal, Tilix     | No és compatible; feu servir el reenviament d'X11 (vegeu avall) |
| PyCharm i altres terminals de JetBrains   | No és compatible                                 |

Per provar el terminal sense el Navigator, executeu això al servidor i després enganxeu al vostre ordinador:

```sh
printf '\e]52;c;%s\a' "$(printf hello | base64)"
```

Si arriba `hello`, copiar des del Navigator també funcionarà. Si no, el terminal ignora OSC 52.

OSC 52 també pot *llegir* el porta-retalls, però la majoria de terminals ho refusen o us ho pregunten abans, de manera
que per enganxar des de fora feu servir la tecla d'enganxar del terminal.

### En tots dos sentits: el reenviament d'X11

ssh pot portar connexions X11 del servidor de tornada al vostre ordinador. Llavors el servidor obté un `DISPLAY` que duu
al vostre escriptori, i l'eina de porta-retalls del Navigator al servidor arriba al **vostre** porta-retalls, per copiar i
per enganxar, sigui el que sigui que admeti el terminal.

Us cal:

- **Al vostre ordinador**: un servidor X. Qualsevol escriptori X11 en té un; a Wayland, XWayland fa la feina i comparteix
  el porta-retalls amb els programes de Wayland.
- **Al servidor**: `xclip` (o `xsel`) i `xauth` (`sudo apt install xclip xauth`, o `sudo dnf install xclip
  xorg-x11-xauth`), i `X11Forwarding yes` a `/etc/ssh/sshd_config`, que la majoria de distribucions ja tenen
  establert. Comproveu-ho amb `sudo sshd -T | grep -i x11forwarding`.

Després connecteu amb **`-Y`**:

```sh
ssh -Y user@server
```

La primera vegada, potser veureu `/usr/bin/xauth: file /home/user/.Xauthority does not exist`. És innocu: `xauth` crea el
fitxer i el missatge no torna. Per comprovar que funciona:

```sh
echo $DISPLAY                            # something like localhost:10.0
echo hello | xclip -selection clipboard  # then paste on your computer
```

Inicieu el Navigator des d'aquesta mateixa sessió, amb *Usa el porta-retalls del sistema* activat. Per reenviar X11 cada
vegada que connecteu amb aquest servidor, afegiu això a `~/.ssh/config` al vostre ordinador:

```
Host server
    ForwardX11 yes
    ForwardX11Trusted yes
```

Coses que cal saber:

- **Seguretat.** `-Y` confia al servidor la vostra sessió X: un programa que hi hagi, o qualsevol amb root allà, pot
  llegir les vostres pulsacions de tecles, la vostra pantalla i el vostre porta-retalls mentre sou connectat. Feu-lo
  servir només amb servidors de confiança. `-X` simple restringeix el servidor, però la restricció també pot impedir que
  `xclip` llegeixi el vostre porta-retalls, de manera que és possible que enganxar no funcioni.
- **Enganxar té un petit retard.** Cada enganxada del Navigator inicia `xclip` al servidor, que va a buscar el vostre
  porta-retalls per la xarxa. Uns quants centenars de mil·lisegons és normal per Internet. La tecla d'enganxar del
  terminal evita el viatge d'anada i tornada. Si la recerca triga més de 2 segons, el Navigator es rendeix i enganxa la
  seva pròpia darrera còpia.
- **Una còpia pot desaparèixer en desconnectar.** `xclip` continua servint el text copiat des del servidor, de manera que
  enganxeu-lo en algun lloc del vostre ordinador abans de sortir si el necessiteu després.

### A tmux o screen

A **tmux**, deixeu que tmux passi les peticions de còpia OSC 52 al vostre terminal afegint això a `~/.tmux.conf`:

```
set -g set-clipboard on
```

El reenviament d'X11 funciona a tmux sempre que la sessió de tmux s'hagi iniciat des d'una sessió ssh amb reenviament. Una
sessió creada abans, o tornada a connectar des d'una connexió nova, conserva el `DISPLAY` antic. Executeu-hi `export
DISPLAY=...` amb el valor nou, o inicieu el Navigator en una finestra nova de tmux.

Si un terminal imprimeix brossa quan copieu, podeu desactivar la via del terminal iniciant el Navigator amb
`NAVKIT_CLIPBOARD=off nav`.

## Resolució de problemes

**Copiar no fa res, o el text no arriba als altres programes.**
No hi ha cap eina de porta-retalls instal·lada, i el terminal ignora la petició del Navigator. Instal·leu `xclip` o
`wl-clipboard` (vegeu [Inici ràpid](#inici-ràpid)).

**Enganxar enganxa text antic, no el que acabo de copiar en un altre programa.**
El Navigator no ha pogut llegir el porta-retalls de l'escriptori i ha fet servir la seva pròpia darrera còpia.
Instal·leu una eina de porta-retalls. Al Ghostty també podeu establir `clipboard-read = allow`. Fins llavors, feu servir
la tecla d'enganxar del terminal (Ctrl+Shift+V).

**Shift+Ins enganxa una cosa diferent de Ctrl+V.**
El terminal ha capturat Shift+Ins i ha enganxat la *selecció primària* (l'últim text que heu ressaltat a qualsevol lloc)
en comptes del porta-retalls. Al Ghostty, deslligueu-la com s'ha mostrat. A l'xfce4-terminal i al GNOME Terminal, feu
servir Ctrl+V.

**Una tecla no fa res en absolut.**
El terminal o l'escriptori probablement es reserva aquesta tecla. Des d'una còpia de les fonts del Navigator podeu veure
què arriba realment:

```sh
./venv/bin/python tools/keyprobe.py
```

Premeu la tecla. Si no s'imprimeix res, el terminal se l'ha quedada. Premeu `q` dues vegades per sortir. Feu servir una
altra de les tecles llistades més amunt, o assigneu-ne una de pròpia (secció següent).

**Per ssh, el text copiat no arriba mai al meu ordinador.**
El servidor no té escriptori, i el terminal local ignora OSC 52. Feu servir el reenviament d'X11 (`ssh -Y`), o un terminal
compatible amb OSC 52; vegeu [En un servidor remot per ssh](#en-un-servidor-remot-per-ssh).

**Per ssh, enganxar triga un moment.**
Amb el reenviament d'X11, cada enganxada va a buscar el vostre porta-retalls per la xarxa. Feu servir la tecla d'enganxar
del terminal (Ctrl+Shift+V) per al text del vostre ordinador; no necessita el viatge d'anada i tornada.

**Funciona en un terminal i en un altre no.**
Això és normal. Comproveu aquest terminal a [Notes sobre els terminals](#notes-sobre-els-terminals).

## Canviar les tecles

Totes les tecles són vostres per canviar-les a **Opcions > Configuració > Dreceres de teclat**, o a
`~/.config/navigator/keybindings.ini`. Una ordre pot tenir diverses tecles, separades per comes:

```ini
clipboard_cut = shift+delete, ctrl+x, ctrl+alt+x
clipboard_copy = ctrl+insert, ctrl+c, ctrl+alt+c
clipboard_paste = shift+insert, ctrl+v, ctrl+alt+v
```

Una tecla només pot pertànyer a una ordre al mateix lloc. Per donar Ctrl+C a una altra cosa a l'editor, traieu-la primer
de `clipboard_copy`.

El Navigator escriu el fitxer amb tots els valors per defecte la primera vegada que s'inicia, i conserva el que hi ha
escrit. Si el fitxer és anterior a un canvi dels valors per defecte, conserva les tecles antigues. Trieu l'ordre al
diàleg Dreceres de teclat i premeu **Predeterm.** per prendre les noves.
