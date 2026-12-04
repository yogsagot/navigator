# Pagkopya at pag-paste sa Navigator

Mas komplikado ang pagkopya at pag-paste sa loob ng isang programa sa terminal kaysa sa inaakala. Walang sariling window
ang Navigator, kaya hindi ito direktang makakausap ang clipboard ng iyong desktop gaya ng graphical na editor. May dalawa
itong paraan para maabot ito:

- **Isang maliit na clipboard tool** na naka-install sa iyong computer (`xclip` o `xsel` sa X11, `wl-clipboard` sa
  Wayland). Ibinibigay ng Navigator ang teksto sa tool, at inilalagay ito ng tool sa clipboard. Ito ang maaasahang paraan.
- **Ang iyong terminal.** Maaaring hilingin ng Navigator sa terminal na ilagay ang teksto sa clipboard, o basahin ito
  pabalik. May mga terminal na ginagawa ito, may nagtatanong muna sa iyo, at may ganap na hindi pumapansin sa hiling.

Bukod pa rito, may mga key na itinatabi ng mga terminal para sa sarili nila, kaya ang key na kumokopya sa isang terminal
ay maaaring hindi makarating sa Navigator sa iba. Ipinapaliwanag ng gabay na ito kung ano ang gumagana saan, at kung paano
ito i-set up para gumana ang lahat.

## Mabilis na pagsisimula

1. **Mag-install ng clipboard tool.** Alamin kung anong uri ng desktop session ang gamit mo:

   ```sh
   echo $XDG_SESSION_TYPE
   ```

   Pagkatapos ay i-install ang tool para rito:

   | Session   | Debian, Ubuntu, Mint          | Fedora                         |
   |-----------|-------------------------------|--------------------------------|
   | `x11`     | `sudo apt install xclip`      | `sudo dnf install xclip`       |
   | `wayland` | `sudo apt install wl-clipboard` | `sudo dnf install wl-clipboard` |

   Kasing-husay ng `xclip` ang `xsel`; isa lamang sa kanila ang kailangan mo.

2. **Sa editor, gamitin ang Ctrl+C, Ctrl+X at Ctrl+V.** Gumagana ang mga ito sa bawat terminal na nasubukan hanggang ngayon.

3. **Kung gumagamit ka ng Ghostty**, idagdag ang mga linyang ito sa `~/.config/ghostty/config` (o `config.ghostty`) at
   i-restart ang Ghostty:

   ```
   keybind = ctrl+insert=unbind
   keybind = shift+insert=unbind
   ```

Iyon na ang kailangan ng karamihan. Ang natitirang bahagi ng gabay na ito ay ang mga detalye sa likod nito. Tumatakbo ba
ang Navigator sa isang server sa pamamagitan ng ssh? Tingnan ang [Sa remote server sa pamamagitan ng ssh](#sa-remote-server-sa-pamamagitan-ng-ssh).

## Mga key

Nakadepende ang mga key kung nasaan ka sa Navigator.

### Sa editor (F4)

| Para | Pindutin                            |
|------|-------------------------------------|
| Kopyahin | **Ctrl+C**, Ctrl+Ins o Ctrl+Alt+C |
| I-cut | **Ctrl+X**, Shift+Del o Ctrl+Alt+X |
| I-paste | **Ctrl+V**, Shift+Ins o Ctrl+Alt+V |
| Burahin ang markadong block nang hindi kinokopya | Ctrl+Del |

Lahat ng apat ay nasa itaas din ng menu na **Editor** (sa menu bar habang aktibo ang isang editor).

Gumagana ang Copy at Cut sa markadong block. Para magmarka ng block, pindutin nang matagal ang Shift habang ginagalaw ang
cursor, o mag-drag gamit ang mouse.

May tatlong set ng mga key dahil walang iisang set na gumagana saanman:

- Ang **Ctrl+Ins / Shift+Del / Shift+Ins** ay ang orihinal na mga key ng DOS Navigator. May mga terminal na itinatabi ang
  Ctrl+Ins at Shift+Ins para sa sarili nila (tingnan ang [Mga tala sa terminal](#mga-tala-sa-terminal)).
- Ang **Ctrl+C / Ctrl+X / Ctrl+V** ay ang mga key na ginagamit ng lahat ng ibang programa.
- Ang **Ctrl+Alt+C / Ctrl+Alt+X / Ctrl+Alt+V** ay isang reserbang set, kung sakaling kunin ng iyong terminal o desktop ang
  dalawa pa.

> **Galing ka ba sa DOS Navigator?** Ginamit ng editor nito ang Ctrl+C, Ctrl+X at Ctrl+V para sa Page Down, cursor pababa
> at sa toggle ng insert/overwrite (mga key ng WordStar). Ginagamit ito ng Navigator para sa clipboard sa halip. Ginagawa
> pa rin ng PgDn, Down at Ins ang mga gawaing iyon. Ang iba pang key ng WordStar (Ctrl+K…, Ctrl+Q…, Ctrl+E, Ctrl+S at iba
> pa) ay hindi rin naka-bind bilang default; i-load ang `keybindings_wordstar.ini` mula sa Mga opsyon > Configuration >
> Mga key binding > I-load para maibalik ang mga ito, o ang `keybindings_dn151.ini` para makuha rin ang Ctrl+C/X/V ng DN.

### Sa mga input line ng dialog at sa command line

| Para  | Pindutin                                                                                             |
|-------|------------------------------------------------------------------------------------------------------|
| Kopyahin | Ctrl+Ins: kinokopya ang napili, o ang buong linya kung walang napili. Kinokopya ng Ctrl+C ang napili. |
| I-cut | Shift+Del                                                                                            |
| I-paste | Shift+Ins o Ctrl+V                                                                                 |

Para pumili ng teksto sa isang linya, pindutin nang matagal ang Shift at igalaw ang cursor, o mag-drag gamit ang mouse.

Sa command line sa ilalim ng mga panel, **ang Ctrl+E at Ctrl+X ay umaatras at sumusulong sa kasaysayan ng mga utos**, kaya
hindi nagka-cut ang Ctrl+X doon.

### Sa console (Ctrl+O)

Pumili ng teksto sa pamamagitan ng pag-drag gamit ang mouse, o mag-double click ng salita. Pagkatapos:

| Para  | Pindutin                                                                |
|-------|-------------------------------------------------------------------------|
| Kopyahin | Ctrl+Ins, o Ctrl+C kapag walang tumatakbong programa                 |
| I-paste | Ang sariling paste key ng iyong terminal (karaniwang Ctrl+Shift+V), o isang middle click |

Kapag may programang tumatakbo sa console, napupunta sa programang iyon ang Ctrl+C (karaniwan ay para ihinto ito), gaya
ng inaasahan mo. Napupunta rin sa tumatakbong programa ang tekstong pini-paste mo.

### Iba pang paraan ng pagkopya

- **Calculator**: ang button na *Kopyahin* (Classic) at *Calculator > Kopyahin* (bawat mukha) ay naglalagay ng resulta sa
  clipboard.
- **Screen grabber** (Alt+Shift+Ins): ilipat at palakihin ang lugar gamit ang mga arrow at Shift+arrow, pagkatapos ay
  pindutin ang Enter para kopyahin ang bahaging iyon ng screen bilang teksto -- o i-drag ang lugar gamit ang mouse, at
  makokopya ito pagbitaw mo. Ang Esc o right click ay aalis nang walang kinokopya.
- **Kabuuan ng column** (Alt+Ins sa editor, na naka-on ang mga patayong block): sinasama ang mga numero sa markadong
  column at inilalagay ang kabuuan sa clipboard.

## Ang mouse at ang primary selection

Sa Linux, may dalawang clipboard talaga:

- ang **clipboard**, pinupunan ng Copy at binabasa ng Paste;
- ang **primary selection**, pinupunan sa pamamagitan lamang ng pagpili ng teksto at pini-paste gamit ang middle mouse
  button.

Sinusunod ng Navigator ang parehong kumbensyon. Kapag nag-drag ka sa teksto sa editor, console o input line, nagiging
primary selection ito, at ang **middle click** ay nagpa-paste ng primary selection. Ang **double click** ay pumipili ng
salita.

Dahil ginagamit mismo ng Navigator ang mouse, hindi maaabot ang sariling pagpili ng mouse ng iyong terminal habang
tumatakbo ang Navigator. Para magamit pa rin ito (para pumili ng teksto sa paraan ng terminal, o abutin ang right-click
menu nito), **pindutin nang matagal ang Shift** habang nagda-drag o nagki-click. Gumagana ito sa karamihan ng mga terminal.

## Ang sariling paste ng iyong terminal

May sariling paste key ang iyong terminal, karaniwang **Ctrl+Shift+V**, at isang item na Paste sa menu nito. Ginagawa ng
terminal ang paste na iyon: tina-type nito sa Navigator ang clipboard ng desktop na parang ikaw ang nag-type. Gumagana
ito anuman ang mga setting ng Navigator at naka-install man o hindi ang isang clipboard tool.

Kaya naman maaaring gumana nang maayos ang pag-paste ng tekstong kinopya sa ibang programa habang hindi gumagana ang
pagkopya *palabas* ng Navigator: ang unang direksyon ay trabaho ng terminal, ang pangalawa ay sa Navigator.

## Ang setting na "Use system clipboard"

**Mga opsyon > Configuration > System Setup > Gamitin ang system clipboard**

- **On** (ang default): inilalagay ng Copy ang teksto sa clipboard ng iyong desktop, para ma-paste ito ng ibang programa,
  at binabasa ng Paste ang clipboard ng desktop.
- **Off**: nagtatago ang Navigator ng sarili nitong pribadong clipboard, gaya ng ginawa ng DOS Navigator. Walang
  kinokopya mo ang lumalabas sa Navigator. Dinadala pa rin ng sariling paste ng iyong terminal (Ctrl+Shift+V) ang laman ng
  clipboard ng desktop.

Laging nagtatabi ang Navigator ng sarili nitong kopya ng huli mong kinopya, anuman ang setting na ito.

## Mga tala sa terminal

May mga terminal na itinatabi ang ilang key para sa sarili nila bago pa makita ng Navigator, at magkakaiba sila kung
pinapayagan nilang gamitin ng programa ang clipboard.

| Terminal                                  | Kinukuha para sa sarili                       | Pinapayagan ang Navigator na gamitin ang clipboard | Ano ang gagawin                          |
|-------------------------------------------|-----------------------------------------------|----------------------------------|------------------------------------------|
| **Ghostty**                               | Ctrl+Ins, Shift+Ins, Shift+PgUp/PgDn/Home/End | Copy: oo. Paste: nagtatanong muna sa iyo | I-unbind ang mga key (sa ibaba)     |
| **xfce4-terminal, GNOME Terminal, Tilix** | Ctrl+Ins, Shift+Ins (hindi mababago)          | Hindi                            | Mag-install ng clipboard tool; gamitin ang Ctrl+C/X/V |
| **PyCharm at iba pang terminal ng JetBrains** | –                                         | Hindi                            | Mag-install ng clipboard tool            |

### Ghostty

Bilang default, ginagamit ng Ghostty ang **Ctrl+Ins** para kopyahin ang sariling pagpili nito at ang **Shift+Ins** para
i-paste ang primary selection, kaya hindi kailanman nakakarating sa Navigator ang mga key na iyon. Ginagamit din nito ang
Shift+PgUp, Shift+PgDn, Shift+Home at Shift+End para mag-scroll, na kailangan ng editor para sa pagmamarka ng teksto.
Idagdag ito sa config file ng Ghostty at i-restart ang Ghostty (isara ang bawat window; hindi sapat ang bagong tab):

```
keybind = ctrl+insert=unbind
keybind = shift+insert=unbind
keybind = shift+page_up=unbind
keybind = shift+page_down=unbind
keybind = shift+home=unbind
keybind = shift+end=unbind
```

Maaari ka pa ring kumopya at mag-paste sa mismong Ghostty gamit ang Ctrl+Shift+C at Ctrl+Shift+V.

Humihingi ng pahintulot ang Ghostty bago *makabasa* ng clipboard ang isang programa. Kung wala kang naka-install na
clipboard tool, hindi naghihintay ang Navigator sa sagot mo at ipini-paste na lang nito ang huli nitong kopya. Para
mabasa ng Navigator ang clipboard nang hindi nagtatanong, idagdag ang:

```
clipboard-read = allow
```

Para makita kung aling mga key ang naka-bind sa Ghostty, patakbuhin ang `ghostty +list-keybinds --default`.

### xfce4-terminal, GNOME Terminal, Tilix

Ang mga terminal na ito ay pawang gawa sa iisang library (VTE), na mismong humahawak sa **Ctrl+Ins** (kopya) at
**Shift+Ins** (i-paste ang primary selection). Walang setting para ibalik ang mga key na ito, kaya gamitin sa halip ang
**Ctrl+C / Ctrl+X / Ctrl+V** (o Ctrl+Alt+C / X / V).

Binabalewala rin nila ang mga hiling ng programa na gamitin ang clipboard, kaya **kailangan ang clipboard tool** para sa
pagkopya palabas ng Navigator.

Sa **xfce4-terminal**, buksan din ang *Edit > Preferences > Advanced* at i-on ang **Disable all menu access keys** at
**Disable menu shortcut key**. Kung hindi, bubuksan ng terminal ang sarili nitong mga menu sa Alt+E, Alt+F, Alt+V, Alt+T,
Alt+B, Alt+H at F10, na ginagamit ng Navigator. Walang kinalaman ito sa clipboard, pero ito ang susunod mong
mababangga.

### PyCharm at iba pang JetBrains IDE

Binabalewala ng built-in na terminal ang mga hiling ng programa na gamitin ang clipboard, kaya mag-install ng clipboard
tool. Kapag naka-off ang *Gamitin ang system clipboard*, gumagana ang pagkopya at pag-paste sa loob ng Navigator nang
walang tool.

## Kung walang clipboard tool

Gumagana pa rin ang Navigator kahit walang naka-install na clipboard tool:

- Gumagana ang pagkopya at pag-paste **sa loob ng Navigator**. Kapag hindi mabasa ang clipboard ng desktop, ipini-paste
  ng Navigator ang huli nitong kopya. Sa unang beses na mangyari ito, may mensaheng nagmumungkahing mag-install ng
  clipboard tool.
- Gumagana lamang ang pagkopya **palabas ng Navigator** papunta sa ibang programa kung tinatanggap ng iyong terminal ang
  hiling (oo sa Ghostty; hindi sa xfce4-terminal, GNOME Terminal at PyCharm).
- Laging gumagana ang pag-paste **papasok sa Navigator** mula sa ibang programa gamit ang sariling paste key ng iyong
  terminal (Ctrl+Shift+V).

Ang problema ay maaaring i-paste ng Paste ng Navigator ang *huli mong kinopya sa Navigator*, hindi ang kinopya mo sa
ibang programa pagkatapos.

## Sa remote server sa pamamagitan ng ssh

Kapag pinatakbo mo ang Navigator sa ibang makina sa pamamagitan ng ssh, tumatakbo ang Navigator *doon*, pero ang
clipboard na gusto mo ay nasa *iyong* computer. Hindi sapat ang clipboard tool sa server: walang desktop ang server, kaya
walang mapaglalagyan ng teksto ang `xclip` doon. May tatlong paraan para tulayan ang agwat, at maaari kang gumamit ng higit
sa isa.

**Laging gumagana ang pagkopya at pag-paste sa loob ng Navigator**, anuman ang i-set up mo. Kapag hindi maabot ang
clipboard sa iyong computer, ipini-paste ng Navigator ang huli nitong kopya.

### Pag-paste papasok: ang paste key ng iyong terminal

Ang sariling paste ng iyong terminal (karaniwang **Ctrl+Shift+V**, o ang menu nito) ay nagta-type ng iyong lokal na
clipboard sa ssh session. Walang kailangang i-set up at ito ang pinakamabilis na paraan para magdala ng teksto mula sa
iyong computer, dahil walang kailangang bumiyahe pabalik para kunin ito. Kailangan lamang ang mga paste key ng Navigator
para sa tekstong kinopya mo sa loob ng Navigator.

### Pagkopya palabas: ang iyong terminal (OSC 52)

Hinihiling ng Navigator sa iyong lokal na terminal na ilagay ang kinopyang teksto sa iyong clipboard, gamit ang isang
tampok ng terminal na tinatawag na OSC 52. Naglalakbay ang hiling sa ssh connection gaya ng anumang ibang output, kaya
wala itong kailangan sa server. Nakadepende kung gagana ito sa iyong **lokal** na terminal:

| Terminal                                  | Pagkopya palabas                                 |
|-------------------------------------------|--------------------------------------------------|
| Ghostty, WezTerm, foot                    | Gumagana                                         |
| kitty                                     | Gumagana (dapat payagan ng `clipboard_control` ang `write-clipboard`, gaya ng default) |
| Alacritty                                 | Gumagana (hindi dapat `Disabled` ang `osc52` sa `[terminal]`) |
| xfce4-terminal, GNOME Terminal, Tilix     | Hindi suportado; gamitin ang X11 forwarding (sa ibaba) |
| PyCharm at iba pang terminal ng JetBrains | Hindi suportado                                  |

Para subukan ang iyong terminal nang walang Navigator, patakbuhin ito sa server at pagkatapos ay mag-paste sa iyong
computer:

```sh
printf '\e]52;c;%s\a' "$(printf hello | base64)"
```

Kung dumating ang `hello`, gumagana rin ang pagkopya palabas ng Navigator. Kung hindi, binabalewala ng iyong terminal ang
OSC 52.

Maaari ring *magbasa* ng clipboard ang OSC 52, pero tumatanggi o nagtatanong muna ang karamihan sa mga terminal, kaya para
sa pag-paste papasok, gamitin ang paste key ng terminal.

### Parehong direksyon: X11 forwarding

Kayang dalhin ng ssh ang mga koneksyon ng X11 mula sa server pabalik sa iyong computer. Magkakaroon ang server ng
`DISPLAY` na patungo sa iyong desktop, at maaabot ng clipboard tool ng Navigator sa server ang **iyong** clipboard, sa
pagkopya at pag-paste, anuman ang suportado ng iyong terminal.

Kailangan mo ang:

- **Sa iyong computer**: isang X server. Mayroon ang anumang X11 desktop; sa Wayland, ang XWayland ang gumagawa nito at
  ibinabahagi ang clipboard sa mga programang Wayland.
- **Sa server**: `xclip` (o `xsel`) at `xauth` (`sudo apt install xclip xauth`, o `sudo dnf install xclip
  xorg-x11-xauth`), at `X11Forwarding yes` sa `/etc/ssh/sshd_config`, na itinakda na ng karamihan ng mga distribution.
  Tingnan gamit ang `sudo sshd -T | grep -i x11forwarding`.

Pagkatapos ay kumonekta gamit ang **`-Y`**:

```sh
ssh -Y user@server
```

Sa unang beses, maaari mong makita ang `/usr/bin/xauth: file /home/user/.Xauthority does not exist`. Hindi ito
nakakapinsala: ginagawa ng `xauth` ang file at hindi na babalik ang mensahe. Para tiyaking gumagana ito:

```sh
echo $DISPLAY                            # something like localhost:10.0
echo hello | xclip -selection clipboard  # then paste on your computer
```

Simulan ang Navigator mula sa parehong session na iyon, na naka-on ang *Gamitin ang system clipboard*. Para mag-forward ng
X11 sa bawat pagkonekta mo sa server na iyon, idagdag ito sa `~/.ssh/config` sa iyong computer:

```
Host server
    ForwardX11 yes
    ForwardX11Trusted yes
```

Mga dapat malaman:

- **Seguridad.** Pinagkakatiwalaan ng `-Y` ang server sa iyong X session: ang isang programa roon, o sinumang may root
  doon, ay nababasa ang iyong mga keystroke, screen at clipboard habang nakakonekta ka. Gamitin lamang ito sa mga server
  na pinagkakatiwalaan mo. Nililimitahan ng payak na `-X` ang server, pero maaari ring pigilan ng limitasyon ang `xclip`
  na basahin ang iyong clipboard, kaya maaaring hindi gumana ang pag-paste.
- **May maikling pagkaantala ang pag-paste.** Bawat paste ng Navigator ay nagsisimula ng `xclip` sa server, na kumukuha ng
  iyong clipboard sa network. Normal ang ilang daang millisecond sa internet. Iniiwasan ng paste key ng iyong terminal ang
  biyaheng iyon. Kung lumampas sa 2 segundo ang pagkuha, sumusuko ang Navigator at ipini-paste ang huli nitong kopya.
- **Maaaring mawala ang kopya kapag nag-disconnect ka.** Patuloy na naghahain ang `xclip` ng kinopyang teksto mula sa
  server, kaya i-paste ito sa kung saan sa iyong computer bago ka mag-log out kung kailangan mo ito pagkatapos.

### Sa tmux o screen

Sa loob ng **tmux**, hayaan ang tmux na ipasa sa iyong terminal ang mga hiling ng pagkopya ng OSC 52 sa pamamagitan ng
pagdaragdag nito sa `~/.tmux.conf`:

```
set -g set-clipboard on
```

Gumagana ang X11 forwarding sa tmux basta nagsimula ang tmux session mula sa isang ssh session na may forwarding. Ang
session na ginawa nang mas maaga, o muling ikinabit mula sa bagong koneksyon, ay nananatili sa lumang `DISPLAY`. Patakbuhin
doon ang `export DISPLAY=...` na may bagong halaga, o simulan ang Navigator sa bagong tmux window.

Kung nagpi-print ng basura ang isang terminal kapag kumokopya ka, maaari mong patayin ang ruta ng terminal sa pamamagitan
ng pagsisimula ng Navigator gamit ang `NAVKIT_CLIPBOARD=off nav`.

## Pag-troubleshoot

**Walang ginagawa ang Copy, o hindi dumarating ang teksto sa ibang mga programa.**
Walang naka-install na clipboard tool, at binabalewala ng iyong terminal ang hiling ng Navigator. I-install ang `xclip` o
`wl-clipboard` (tingnan ang [Mabilis na pagsisimula](#mabilis-na-pagsisimula)).

**Lumang teksto ang ipini-paste ng Paste, hindi ang kakakopya ko lang sa ibang programa.**
Hindi mabasa ng Navigator ang clipboard ng desktop at ginamit ang huli nitong kopya. Mag-install ng clipboard tool. Sa
Ghostty, maaari mo ring itakda ang `clipboard-read = allow`. Hanggang doon, gamitin ang paste key ng iyong terminal
(Ctrl+Shift+V).

**Iba ang ipini-paste ng Shift+Ins kaysa sa Ctrl+V.**
Nahuli ng iyong terminal ang Shift+Ins at ipinaste ang *primary selection* (ang huling tekstong na-highlight mo kahit saan)
sa halip na ang clipboard. Sa Ghostty, i-unbind ito gaya ng ipinakita sa itaas. Sa xfce4-terminal at GNOME Terminal,
gamitin ang Ctrl+V.

**Walang ginagawa ang isang key.**
Malamang na itinatabi ng iyong terminal o desktop ang key na iyon. Mula sa source checkout ng Navigator, makikita mo kung
ano talaga ang dumarating:

```sh
./venv/bin/python tools/keyprobe.py
```

Pindutin ang key. Kung walang nai-print, itinabi ito ng terminal. Pindutin ang `q` nang dalawang beses para lumabas. Gamitin
ang isa pa sa mga key na nakalista sa itaas, o mag-bind ng sarili mo (sa susunod na seksyon).

**Sa ssh, hindi kailanman nakakarating sa aking computer ang kinopyang teksto.**
Walang desktop ang server, at binabalewala ng iyong lokal na terminal ang OSC 52. Gamitin ang X11 forwarding (`ssh -Y`),
o isang terminal na sumusuporta sa OSC 52; tingnan ang [Sa remote server sa pamamagitan ng ssh](#sa-remote-server-sa-pamamagitan-ng-ssh).

**Sa ssh, may pagkaantala ang pag-paste.**
Sa X11 forwarding, bawat paste ay kumukuha ng iyong clipboard sa network. Gamitin ang paste key ng iyong terminal
(Ctrl+Shift+V) para sa tekstong mula sa iyong computer; hindi nito kailangan ang biyahe.

**Gumagana ito sa isang terminal at hindi sa iba.**
Inaasahan iyon. Tingnan ang terminal na iyon sa [Mga tala sa terminal](#mga-tala-sa-terminal).

## Pagpapalit ng mga key

Maaari mong baguhin ang bawat key sa **Mga opsyon > Configuration > Mga key binding**, o sa
`~/.config/navigator/keybindings.ini`. Maaaring may ilang key ang isang utos, na pinaghihiwalay ng kuwit:

```ini
clipboard_cut = shift+delete, ctrl+x, ctrl+alt+x
clipboard_copy = ctrl+insert, ctrl+c, ctrl+alt+c
clipboard_paste = shift+insert, ctrl+v, ctrl+alt+v
```

Isang utos lamang ang maaaring may-ari ng isang key sa parehong lugar. Para ibigay ang Ctrl+C sa iba sa editor, alisin
muna ito sa `clipboard_copy`.

Isinusulat ng Navigator ang file na kasama ang lahat ng default nito kapag unang nagsimula, at pinapanatili ang nakasulat
doon. Kung mas luma ang iyong file kaysa sa pagbabago sa mga default, pinapanatili nito ang luma mong mga key. Piliin ang
utos sa dialog ng Mga key binding at pindutin ang **Default** para kunin ang bago.
