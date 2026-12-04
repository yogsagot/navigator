# Kopiranje in lepljenje v Navigatorju

Kopiranje in lepljenje znotraj terminalskega programa je manj preprosto, kot je videti. Navigator nima lastnega okna,
zato ne more neposredno komunicirati z odložiščem vašega namizja, kot to zmore grafični urejevalnik. Do njega pride
na dva načina:

- **Majhno orodje za odložišče**, nameščeno na računalniku (`xclip` ali `xsel` na X11, `wl-clipboard` na Waylandu).
  Navigator preda besedilo orodju, orodje pa ga postavi v odložišče. To je zanesljiva pot.
- **Vaš terminal.** Navigator lahko terminal prosi, naj postavi besedilo v odložišče ali ga prebere nazaj. Nekateri
  terminali to storijo, nekateri vas najprej vprašajo, nekateri pa zahtevo povsem prezrejo.

Poleg tega terminali nekatere tipke obdržijo zase, zato tipka, ki v enem terminalu kopira, v drugem morda nikoli ne
doseže Navigatorja. Ta vodnik pojasnjuje, kaj deluje kje in kako vse nastaviti, da bo preprosto delovalo.

## Hiter začetek

1. **Namestite orodje za odložišče.** Ugotovite, kakšno namizno sejo uporabljate:

   ```sh
   echo $XDG_SESSION_TYPE
   ```

   Nato namestite orodje zanjo:

   | Seja      | Debian, Ubuntu, Mint          | Fedora                         |
   |-----------|-------------------------------|--------------------------------|
   | `x11`     | `sudo apt install xclip`      | `sudo dnf install xclip`       |
   | `wayland` | `sudo apt install wl-clipboard` | `sudo dnf install wl-clipboard` |

   `xsel` deluje enako kot `xclip`; potrebujete le enega od njiju.

2. **V urejevalniku uporabljajte Ctrl+C, Ctrl+X in Ctrl+V.** Delujejo v vseh doslej preizkušenih terminalih.

3. **Če uporabljate Ghostty**, dodajte te vrstice v `~/.config/ghostty/config` (ali `config.ghostty`) in znova
   zaženite Ghostty:

   ```
   keybind = ctrl+insert=unbind
   keybind = shift+insert=unbind
   ```

To je vse, kar večina ljudi potrebuje. Preostanek vodnika so podrobnosti. Navigator poganjate na strežniku prek
ssh? Glejte [Na oddaljenem strežniku prek ssh](#na-oddaljenem-strežniku-prek-ssh).

## Tipke

Tipke so odvisne od tega, kje v Navigatorju ste.

### V urejevalniku (F4)

| Za                                         | Pritisnite                          |
|--------------------------------------------|-------------------------------------|
| Kopiranje                                  | **Ctrl+C**, Ctrl+Ins ali Ctrl+Alt+C |
| Izrez                                      | **Ctrl+X**, Shift+Del ali Ctrl+Alt+X |
| Lepljenje                                  | **Ctrl+V**, Shift+Ins ali Ctrl+Alt+V |
| Brisanje označenega bloka brez kopiranja   | Ctrl+Del                            |

Vsi štirje ukazi so tudi na vrhu menija **Urejevalnik** (v menijski vrstici, dokler je urejevalnik aktiven).

Kopiranje in izrez delujeta na označenem bloku. Blok označite tako, da med premikanjem kazalca držite Shift ali
vlečete z miško.

Nabori tipk so trije, ker noben en nabor ne deluje povsod:

- **Ctrl+Ins / Shift+Del / Shift+Ins** so izvirne tipke DOS Navigatorja. Nekateri terminali Ctrl+Ins in Shift+Ins
  obdržijo zase (glejte [Opombe o terminalih](#opombe-o-terminalih)).
- **Ctrl+C / Ctrl+X / Ctrl+V** so tipke, ki jih uporablja vsak drug program.
- **Ctrl+Alt+C / Ctrl+Alt+X / Ctrl+Alt+V** so rezervni nabor za primer, da vaš terminal ali namizje vzame druga dva.

> **Prihajate iz DOS Navigatorja?** Njegov urejevalnik je uporabljal Ctrl+C, Ctrl+X in Ctrl+V za Page Down, kazalec
> navzdol in preklop vstavljanja/prepisovanja (tipke WordStar). Navigator jih namesto tega uporablja za odložišče.
> PgDn, Down in Ins še vedno opravljajo ta opravila. Tudi druge tipke WordStar (Ctrl+K..., Ctrl+Q..., Ctrl+E, Ctrl+S
> in tako naprej) privzeto niso vezane; naložite `keybindings_wordstar.ini` iz Možnosti > Konfiguracija > Bližnjice
> tipkovnice > Naloži, da jih dobite nazaj, ali `keybindings_dn151.ini`, da dobite tudi DN-jeve Ctrl+C/X/V.

### V vnosnih vrsticah pogovornih oken in v ukazni vrstici

| Za       | Pritisnite                                                                                           |
|----------|------------------------------------------------------------------------------------------------------|
| Kopiranje | Ctrl+Ins: kopira izbor ali celotno vrstico, če ni nič izbrano. Ctrl+C kopira izbor.                 |
| Izrez    | Shift+Del                                                                                            |
| Lepljenje | Shift+Ins ali Ctrl+V                                                                                |

Besedilo v vrstici izberete tako, da držite Shift in premikate kazalec ali vlečete z miško.

V ukazni vrstici pod ploščama **Ctrl+E in Ctrl+X potujeta nazaj in naprej po zgodovini ukazov**, zato Ctrl+X tam ne
izreže.

### V konzoli (Ctrl+O)

Besedilo izberete z vlečenjem z miško ali z dvojnim klikom na besedo. Nato:

| Za        | Pritisnite                                                                      |
|-----------|---------------------------------------------------------------------------------|
| Kopiranje | Ctrl+Ins ali Ctrl+C, ko ne teče noben program                                   |
| Lepljenje | Tipka za lepljenje vašega terminala (običajno Ctrl+Shift+V) ali srednji klik    |

Ko v konzoli teče program, Ctrl+C prejme ta program (običajno, da se ustavi), kot bi pričakovali. Tudi besedilo, ki
ga prilepite, gre tudi programu, ki teče.

### Drugi načini kopiranja

- **Kalkulator**: gumb *Kopiraj* (Classic) in *Kalkulator > Kopiraj* (vsak obraz) postavita rezultat v odložišče.
- **Zajem zaslona** (Alt+Shift+Ins): območje premikate in mu spreminjate velikost s puščicami in Shift+puščicami,
  nato pritisnite Enter, da ta del zaslona kopirate kot besedilo -- ali pa območje izvlecite z miško in kopira se,
  ko spustite. Esc ali desni klik zapusti brez kopiranja.
- **Vsota stolpca** (Alt+Ins v urejevalniku, z vklopljenimi navpičnimi bloki): sešteje števila v označenem stolpcu in
  postavi vsoto v odložišče.

## Miška in primarni izbor

Na Linuxu sta pravzaprav dve odložišči:

- **odložišče**, ki ga napolni Kopiraj in prebere Prilepi;
- **primarni izbor**, ki se napolni že z izbiro besedila in se prilepi s srednjim gumbom miške.

Navigator sledi isti konvenciji. Ko v urejevalniku, konzoli ali vnosni vrstici povlečete čez besedilo, postane
primarni izbor, **srednji klik** pa prilepi primarni izbor. **Dvojni klik** izbere besedo.

Ker Navigator sam uporablja miško, je terminalova lastna izbira z miško med njegovim delovanjem nedosegljiva. Če jo
vseeno želite uporabiti (za izbiro besedila po terminalovo ali za njegov meni z desnim klikom), med vlečenjem ali
klikanjem **držite Shift**. To deluje v večini terminalov.

## Lepljenje v vašem terminalu

Vaš terminal ima svojo tipko za lepljenje, običajno **Ctrl+Shift+V**, in ukaz Prilepi v svojem meniju. To lepljenje
opravi terminal: besedilo odložišča namizja natipka v Navigator, kot da bi ga natipkali vi. Deluje ne glede na
Navigatorjeve nastavitve in ne glede na to, ali je orodje za odložišče nameščeno.

Zato lahko lepljenje besedila, kopiranega v drugem programu, deluje brez težav, kopiranje *iz* Navigatorja pa ne: prvo
smer opravi terminal, drugo Navigator.

## Nastavitev »Uporabi sistemsko odložišče«

**Možnosti > Konfiguracija > Nastavitev sistema > Uporabi sistemsko odložišče**

- **Vklopljeno** (privzeto): Kopiranje postavi besedilo v odložišče vašega namizja, da ga lahko prilepijo drugi
  programi, Lepljenje pa bere odložišče namizja.
- **Izklopljeno**: Navigator hrani zasebno odložišče, kot je to delal DOS Navigator. Nič, kar kopirate, ne zapusti
  Navigatorja. Lepljenje v vašem terminalu (Ctrl+Shift+V) še vedno prinese, kar koli je v odložišču namizja.

Navigator vedno hrani lastno kopijo zadnje kopirane stvari, ne glede na to, kako je to nastavljeno.

## Opombe o terminalih

Nekateri terminali obdržijo tipke zase, še preden jih Navigator sploh vidi, in razlikujejo se po tem, ali programu
dovolijo uporabo odložišča.

| Terminal                                  | Obdrži zase                                   | Navigatorju dovoli odložišče     | Kaj storiti                              |
|-------------------------------------------|-----------------------------------------------|----------------------------------|------------------------------------------|
| **Ghostty**                               | Ctrl+Ins, Shift+Ins, Shift+PgUp/PgDn/Home/End | Kopiranje: da. Lepljenje: vpraša | Odvežite tipke (spodaj)                  |
| **xfce4-terminal, GNOME Terminal, Tilix** | Ctrl+Ins, Shift+Ins (ni mogoče spremeniti)    | Ne                               | Namestite orodje za odložišče; uporabljajte Ctrl+C/X/V |
| **PyCharm in drugi terminali JetBrains**  | –                                             | Ne                               | Namestite orodje za odložišče            |

### Ghostty

Ghostty privzeto uporablja **Ctrl+Ins** za kopiranje lastnega izbora in **Shift+Ins** za lepljenje primarnega
izbora, zato ti tipki nikoli ne dosežeta Navigatorja. Za pomikanje uporablja tudi Shift+PgUp, Shift+PgDn, Shift+Home
in Shift+End, ki jih urejevalnik potrebuje za označevanje besedila. Dodajte to v Ghosttyjevo konfiguracijsko
datoteko in znova zaženite Ghostty (zaprite vsa okna; nov zavihek ne zadošča):

```
keybind = ctrl+insert=unbind
keybind = shift+insert=unbind
keybind = shift+page_up=unbind
keybind = shift+page_down=unbind
keybind = shift+home=unbind
keybind = shift+end=unbind
```

V samem Ghosttyju lahko še vedno kopirate in lepite s Ctrl+Shift+C in Ctrl+Shift+V.

Ghostty vpraša za dovoljenje, preden sme program *prebrati* odložišče. Če nimate nameščenega orodja za odložišče,
Navigator ne čaka na vaš odgovor in prilepi svojo zadnjo kopijo. Da Navigatorju dovolite branje odložišča brez
vprašanja, dodajte:

```
clipboard-read = allow
```

Katere tipke ima Ghostty vezane, vidite z `ghostty +list-keybinds --default`.

### xfce4-terminal, GNOME Terminal, Tilix

Ti terminali so vsi zgrajeni na isti knjižnici (VTE), ki sama obravnava **Ctrl+Ins** (kopiranje) in **Shift+Ins**
(lepljenje primarnega izbora). Nastavitve, ki bi ti tipki vrnila, ni, zato namesto tega uporabljajte
**Ctrl+C / Ctrl+X / Ctrl+V** (ali Ctrl+Alt+C / X / V).

Prezrejo tudi zahteve programa po uporabi odložišča, zato je za kopiranje iz Navigatorja **orodje za odložišče
obvezno**.

V **xfce4-terminal** odprite še *Edit > Preferences > Advanced* in vklopite **Disable all menu access keys** in
**Disable menu shortcut key**. Sicer terminal odpira lastne menije ob Alt+E, Alt+F, Alt+V, Alt+T, Alt+B, Alt+H in
F10, ki jih uporablja Navigator. Z odložiščem to nima zveze, a je naslednja stvar, na katero bi naleteli.

### PyCharm in drugi JetBrains IDE

Vgrajeni terminal prezre zahteve programa po uporabi odložišča, zato namestite orodje za odložišče. Ko je
*Uporabi sistemsko odložišče* izklopljeno, kopiranje in lepljenje znotraj Navigatorja deluje brez njega.

## Brez orodja za odložišče

Navigator deluje tudi brez nameščenega orodja za odložišče:

- Kopiranje in lepljenje **znotraj Navigatorja** delujeta. Kadar odložišča namizja ni mogoče prebrati, Navigator
  prilepi svojo zadnjo kopijo. Prvič, ko se to zgodi, sporočilo predlaga namestitev orodja za odložišče.
- Kopiranje **iz Navigatorja** v druge programe deluje samo, če terminal zahtevo sprejme (Ghostty jo; xfce4-terminal,
  GNOME Terminal in PyCharm ne).
- Lepljenje **v Navigator** iz drugih programov vedno deluje s tipko za lepljenje vašega terminala (Ctrl+Shift+V).

Težava je v tem, da Navigatorjevo Lepljenje takrat morda prilepi, kar ste *nazadnje kopirali v Navigatorju*, ne tistega,
kar ste od takrat kopirali v drugem programu.

## Na oddaljenem strežniku prek ssh

Ko poganjate Navigator na drugem računalniku prek ssh, Navigator teče *tam*, odložišče, ki ga želite, pa je na
*vašem* računalniku. Orodje za odložišče na strežniku samo ne more pomagati: strežnik nima namizja, zato `xclip` tam
nima kam postaviti besedila. Vrzel je mogoče premostiti na tri načine, uporabite pa jih lahko več hkrati.

**Kopiranje in lepljenje znotraj Navigatorja vedno deluje**, karkoli nastavite. Kadar odložišča na vašem računalniku
ni mogoče doseči, Navigator prilepi svojo zadnjo kopijo.

### Lepljenje noter: tipka za lepljenje vašega terminala

Lepljenje v vašem terminalu (običajno **Ctrl+Shift+V** ali njegov meni) natipka vaše lokalno odložišče v sejo ssh.
Ne potrebuje nobene nastavitve in je najhitrejši način, da prinesete besedilo z računalnika, saj se ni treba nič
vračati po njegovo vsebino. Navigatorjeve tipke za lepljenje so potrebne le za besedilo, ki ste ga kopirali znotraj
Navigatorja.

### Kopiranje ven: vaš terminal (OSC 52)

Navigator prosi vaš lokalni terminal, naj kopirano besedilo postavi v vaše odložišče, z uporabo terminalske
zmožnosti, imenovane OSC 52. Zahteva potuje po povezavi ssh kot vsak drug izpis, zato na strežniku ne potrebuje
ničesar. Ali deluje, je odvisno od vašega **lokalnega** terminala:

| Terminal                                  | Kopiranje ven                                    |
|-------------------------------------------|--------------------------------------------------|
| Ghostty, WezTerm, foot                    | Deluje                                           |
| kitty                                     | Deluje (`clipboard_control` mora dovoljevati `write-clipboard`, kot to privzeto dela) |
| Alacritty                                 | Deluje (`osc52` v `[terminal]` ne sme biti `Disabled`) |
| xfce4-terminal, GNOME Terminal, Tilix     | Ni podprto; uporabite posredovanje X11 (spodaj)  |
| PyCharm in drugi terminali JetBrains      | Ni podprto                                       |

Da terminal preizkusite brez Navigatorja, zaženite to na strežniku in nato prilepite na svojem računalniku:

```sh
printf '\e]52;c;%s\a' "$(printf hello | base64)"
```

Če `hello` prispe, deluje tudi kopiranje iz Navigatorja. Če ne, vaš terminal OSC 52 prezre.

OSC 52 lahko odložišče tudi *bere*, a večina terminalov to zavrne ali vas najprej vpraša, zato za lepljenje noter
uporabite tipko za lepljenje terminala.

### V obe smeri: posredovanje X11

ssh lahko prenaša povezave X11 s strežnika nazaj na vaš računalnik. Strežnik tedaj dobi `DISPLAY`, ki vodi na vaše
namizje, Navigatorjevo orodje za odložišče na strežniku pa doseže **vaše** odložišče, za kopiranje in lepljenje, ne
glede na to, kaj podpira vaš terminal.

Potrebujete:

- **Na vašem računalniku**: strežnik X. Vsako namizje X11 ga ima; na Waylandu delo opravi XWayland in odložišče deli
  s programi Wayland.
- **Na strežniku**: `xclip` (ali `xsel`) in `xauth` (`sudo apt install xclip xauth` ali `sudo dnf install xclip
  xorg-x11-xauth`) ter `X11Forwarding yes` v `/etc/ssh/sshd_config`, kar večina distribucij že nastavi. Preverite z
  `sudo sshd -T | grep -i x11forwarding`.

Nato se povežite z **`-Y`**:

```sh
ssh -Y user@server
```

Prvič morda vidite `/usr/bin/xauth: file /home/user/.Xauthority does not exist`. To je neškodljivo: `xauth` datoteko
ustvari in sporočila ni več. Da preverite, ali deluje:

```sh
echo $DISPLAY                            # something like localhost:10.0
echo hello | xclip -selection clipboard  # then paste on your computer
```

Navigator zaženite iz iste seje, z vklopljenim *Uporabi sistemsko odložišče*. Da se X11 posreduje ob vsaki povezavi s
tem strežnikom, dodajte to v `~/.ssh/config` na svojem računalniku:

```
Host server
    ForwardX11 yes
    ForwardX11Trusted yes
```

Dobro je vedeti:

- **Varnost.** `-Y` strežniku zaupa vašo sejo X: program na njem ali kdor koli z root tam lahko, dokler ste
  povezani, bere vaše tipkanje, zaslon in odložišče. Uporabite ga samo s strežniki, ki jim zaupate. Navaden `-X`
  strežnik omeji, a omejitev lahko tudi programu `xclip` prepreči branje vašega odložišča, zato lepljenje morda ne bo delovalo.
- **Lepljenje ima kratko zakasnitev.** Vsako Navigatorjevo lepljenje zažene `xclip` na strežniku, ki vaše odložišče
  prenese prek omrežja. Nekaj sto milisekund je prek interneta običajno. Tipka za lepljenje vašega terminala se
  izogne tej poti. Če prenos traja dlje kot 2 sekundi, Navigator obupa in prilepi svojo zadnjo kopijo.
- **Kopija lahko izgine ob odjavi.** `xclip` s strežnika še naprej streže kopirano besedilo, zato ga prilepite
  kam na svojem računalniku, preden se odjavite, če ga potrebujete pozneje.

### V tmuxu ali screenu

V **tmuxu** naj tmux zahteve za kopiranje OSC 52 posreduje vašemu terminalu, tako da v `~/.tmux.conf` dodate:

```
set -g set-clipboard on
```

Posredovanje X11 deluje v tmuxu, če je bila seja tmux zagnana iz seje ssh s posredovanjem. Prej ustvarjena seja ali
znova pripeta iz nove povezave obdrži stari `DISPLAY`. Tam zaženite `export DISPLAY=...` z novo vrednostjo ali
zaženite Navigator v novem oknu tmux.

Če terminal ob kopiranju izpisuje nesmisel, pot prek terminala izklopite tako, da Navigator zaženete z
`NAVKIT_CLIPBOARD=off nav`.

## Odpravljanje težav

**Kopiranje ne naredi nič ali besedilo ne prispe v druge programe.**
Orodje za odložišče ni nameščeno, vaš terminal pa Navigatorjevo zahtevo prezre. Namestite `xclip` ali `wl-clipboard`
(glejte [Hiter začetek](#hiter-začetek)).

**Lepljenje prilepi staro besedilo, ne tistega, kar sem pravkar kopiral v drugem programu.**
Navigator ni mogel prebrati odložišča namizja in je uporabil svojo zadnjo kopijo. Namestite orodje za odložišče. V
Ghosttyju lahko nastavite tudi `clipboard-read = allow`. Do takrat uporabljajte tipko za lepljenje svojega terminala
(Ctrl+Shift+V).

**Shift+Ins prilepi nekaj drugega kot Ctrl+V.**
Vaš terminal je ujel Shift+Ins in prilepil *primarni izbor* (zadnje besedilo, ki ste ga kjer koli označili) namesto
odložišča. V Ghosttyju ga odvežite, kot je prikazano zgoraj. V xfce4-terminal in GNOME Terminal uporabite Ctrl+V.

**Tipka sploh ne naredi ničesar.**
Vaš terminal ali namizje verjetno obdrži to tipko. Iz izvorne kopije Navigatorja lahko vidite, kaj dejansko prispe:

```sh
./venv/bin/python tools/keyprobe.py
```

Pritisnite tipko. Če se ne izpiše nič, jo je terminal obdržal. Za izhod dvakrat pritisnite `q`. Uporabite drugo od zgoraj
naštetih tipk ali vežite svojo (naslednji razdelek).

**Prek ssh kopirano besedilo nikoli ne doseže mojega računalnika.**
Strežnik nima namizja, vaš lokalni terminal pa OSC 52 prezre. Uporabite posredovanje X11 (`ssh -Y`) ali terminal, ki
OSC 52 podpira; glejte [Na oddaljenem strežniku prek ssh](#na-oddaljenem-strežniku-prek-ssh).

**Prek ssh lepljenje traja trenutek.**
S posredovanjem X11 vsako lepljenje prenese vaše odložišče prek omrežja. Za besedilo z vašega računalnika uporabite
tipko za lepljenje terminala (Ctrl+Shift+V); poti ne potrebuje.

**V enem terminalu deluje, v drugem ne.**
To je pričakovano. Preverite ta terminal v [Opombah o terminalih](#opombe-o-terminalih).

## Spreminjanje tipk

Vsaka tipka je vaša za spreminjanje v **Možnosti > Konfiguracija > Bližnjice tipkovnice** ali v
`~/.config/navigator/keybindings.ini`. Ukaz ima lahko več tipk, ločenih z vejicami:

```ini
clipboard_cut = shift+delete, ctrl+x, ctrl+alt+x
clipboard_copy = ctrl+insert, ctrl+c, ctrl+alt+c
clipboard_paste = shift+insert, ctrl+v, ctrl+alt+v
```

Tipka lahko na istem mestu pripada samo enemu ukazu. Če želite Ctrl+C v urejevalniku dati čemu drugemu, ga najprej
vzemite ukazu `clipboard_copy`.

Navigator datoteko ob prvem zagonu zapiše z vsemi privzetimi vrednostmi in obdrži, kar je tam zapisano. Če je vaša
datoteka starejša od spremembe privzetih vrednosti, obdrži vaše stare tipke. Izberite ukaz v oknu Bližnjice
tipkovnice in pritisnite **Privzeto**, da dobite nove.
