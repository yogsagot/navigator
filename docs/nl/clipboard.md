# Kopiëren en plakken in Navigator

Kopiëren en plakken in een terminalprogramma is minder eenvoudig dan het lijkt. Navigator heeft geen eigen venster,
dus het kan niet rechtstreeks met het klembord van uw bureaublad praten zoals een grafische editor dat kan. Het heeft
twee manieren om het te bereiken:

- **Een klein klembordprogramma** dat op uw computer is geïnstalleerd (`xclip` of `xsel` onder X11, `wl-clipboard`
  onder Wayland). Navigator geeft de tekst aan het programma, en het programma zet hem op het klembord. Dit is de
  betrouwbare manier.
- **Uw terminal.** Navigator kan de terminal vragen tekst op het klembord te zetten, of die terug te lezen. Sommige
  terminals doen dat, sommige vragen het u eerst, en sommige negeren het verzoek helemaal.

Daarbovenop houden terminals sommige toetsen voor zichzelf, zodat een toets die in de ene terminal kopieert, in een
andere Navigator misschien nooit bereikt. Deze handleiding legt uit wat waar werkt, en hoe u alles zo instelt dat
het gewoon werkt.

## Snel aan de slag

1. **Installeer een klembordprogramma.** Zoek uit welk soort bureaubladsessie u gebruikt:

   ```sh
   echo $XDG_SESSION_TYPE
   ```

   Installeer dan het programma daarvoor:

   | Sessie    | Debian, Ubuntu, Mint          | Fedora                         |
   |-----------|-------------------------------|--------------------------------|
   | `x11`     | `sudo apt install xclip`      | `sudo dnf install xclip`       |
   | `wayland` | `sudo apt install wl-clipboard` | `sudo dnf install wl-clipboard` |

   `xsel` werkt even goed als `xclip`; u hebt er maar één van nodig.

2. **Gebruik in de editor Ctrl+C, Ctrl+X en Ctrl+V.** Die werken in elke terminal die tot nu toe is getest.

3. **Als u Ghostty gebruikt**, voeg dan deze regels toe aan `~/.config/ghostty/config` (of `config.ghostty`) en
   start Ghostty opnieuw:

   ```
   keybind = ctrl+insert=unbind
   keybind = shift+insert=unbind
   ```

Meer hebben de meeste mensen niet nodig. De rest van deze handleiding is het detail erachter. Draait u Navigator op
een server via ssh? Zie [Op een externe server via ssh](#op-een-externe-server-via-ssh).

## Toetsen

De toetsen hangen af van waar u in Navigator bent.

### In de editor (F4)

| Om                                                 | Druk op                             |
|----------------------------------------------------|-------------------------------------|
| Te kopiëren                                        | **Ctrl+C**, Ctrl+Ins of Ctrl+Alt+C  |
| Te knippen                                         | **Ctrl+X**, Shift+Del of Ctrl+Alt+X |
| Te plakken                                         | **Ctrl+V**, Shift+Ins of Ctrl+Alt+V |
| Het gemarkeerde blok te verwijderen zonder kopie   | Ctrl+Del                            |

Alle vier staan ook bovenaan het menu **Editor** (op de menubalk zolang een editor actief is).

Kopiëren en knippen werken op het gemarkeerde blok. Om een blok te markeren houdt u Shift ingedrukt terwijl u de
cursor verplaatst, of sleept u met de muis.

Er zijn drie sets toetsen omdat geen enkele set overal werkt:

- **Ctrl+Ins / Shift+Del / Shift+Ins** zijn de oorspronkelijke toetsen van DOS Navigator. Sommige terminals houden
  Ctrl+Ins en Shift+Ins voor zichzelf (zie [Opmerkingen per terminal](#opmerkingen-per-terminal)).
- **Ctrl+C / Ctrl+X / Ctrl+V** zijn de toetsen die elk ander programma gebruikt.
- **Ctrl+Alt+C / Ctrl+Alt+X / Ctrl+Alt+V** zijn een reserveset, voor het geval uw terminal of bureaublad de andere
  twee inpikt.

> **Komt u van DOS Navigator?** De editor daarvan gebruikte Ctrl+C, Ctrl+X en Ctrl+V voor Page Down, cursor omlaag en
> het wisselen tussen invoegen en overschrijven (WordStar-toetsen). Navigator gebruikt ze in plaats daarvan voor het
> klembord. PgDn, Down en Ins doen die taken nog steeds. De overige WordStar-toetsen (Ctrl+K…, Ctrl+Q…, Ctrl+E,
> Ctrl+S enzovoort) zijn standaard evenmin gebonden; laad `keybindings_wordstar.ini` via *Opties > Configuratie >
> Toetsenbindingen > Laden* om ze terug te krijgen, of `keybindings_dn151.ini` om ook DN's Ctrl+C/X/V te krijgen.

### In invoerregels van dialoogvensters en op de opdrachtregel

| Om          | Druk op                                                                                                     |
|-------------|-------------------------------------------------------------------------------------------------------------|
| Te kopiëren | Ctrl+Ins: kopieert de selectie, of de hele regel als er niets geselecteerd is. Ctrl+C kopieert een selectie. |
| Te knippen  | Shift+Del                                                                                                   |
| Te plakken  | Shift+Ins of Ctrl+V                                                                                         |

Om tekst in een regel te selecteren houdt u Shift ingedrukt en verplaatst u de cursor, of sleept u met de muis.

Op de opdrachtregel onder de panelen **gaan Ctrl+E en Ctrl+X terug en vooruit door de opdrachtgeschiedenis**, dus
Ctrl+X knipt daar niet.

### In de console (Ctrl+O)

Selecteer tekst door met de muis te slepen, of dubbelklik op een woord. Daarna:

| Om          | Druk op                                                                         |
|-------------|---------------------------------------------------------------------------------|
| Te kopiëren | Ctrl+Ins, of Ctrl+C wanneer er geen programma draait                            |
| Te plakken  | De eigen plaktoets van uw terminal (meestal Ctrl+Shift+V), of een middelste klik |

Wanneer er een programma in de console draait, gaat Ctrl+C naar dat programma (meestal om het te stoppen), zoals u
zou verwachten. Tekst die u plakt gaat ook naar het draaiende programma.

### Andere manieren om te kopiëren

- **Rekenmachine**: de knop *Kopiëren* (Classic) en *Rekenmachine > Kopiëren* (elke weergave) zetten het resultaat op
  het klembord.
- **Schermgrijper** (Alt+Shift+Ins): verplaats het gebied en pas de grootte aan met de pijltoetsen en
  Shift+pijltoetsen, en druk dan op Enter om dat deel van het scherm als tekst te kopiëren -- of sleep het gebied met
  de muis, en het wordt gekopieerd zodra u loslaat. Esc of een rechterklik verlaat het zonder te kopiëren.
- **Kolomsom** (Alt+Ins in de editor, met verticale blokken aan): telt de getallen in de gemarkeerde kolom op en zet
  het totaal op het klembord.

## De muis en de primaire selectie

Onder Linux zijn er eigenlijk twee klemborden:

- het **klembord**, gevuld door Kopiëren en gelezen door Plakken;
- de **primaire selectie**, gevuld door alleen tekst te selecteren en geplakt met de middelste muisknop.

Navigator volgt dezelfde conventie. Wanneer u in de editor, de console of een invoerregel over tekst sleept, wordt die
de primaire selectie, en een **middelste klik** plakt de primaire selectie. Een **dubbelklik** selecteert een woord.

Omdat Navigator zelf de muis gebruikt, is de eigen muisselectie van uw terminal buiten bereik zolang Navigator draait.
Om die toch te gebruiken (om tekst op de manier van de terminal te selecteren, of om bij het rechtermuismenu ervan te
komen), **houdt u Shift ingedrukt** terwijl u sleept of klikt. Dat werkt in de meeste terminals.

## Het eigen plakken van uw terminal

Uw terminal heeft een eigen plaktoets, meestal **Ctrl+Shift+V**, en een item Paste in zijn menu. Dat plakken doet de
terminal: hij typt het klembord van het bureaublad in Navigator alsof u het zelf had getypt. Het werkt ongeacht de
instellingen van Navigator en ongeacht of er een klembordprogramma is geïnstalleerd.

Daarom kan het plakken van tekst die in een ander programma is gekopieerd prima werken, terwijl kopiëren *uit*
Navigator niet werkt: de eerste richting is de taak van de terminal, de tweede die van Navigator.

## De instelling "Systeemklembord gebruiken"

**Opties > Configuratie > Systeeminstellingen > Systeemklembord gebruiken**

- **Aan** (de standaard): Kopiëren zet tekst op het klembord van uw bureaublad, zodat andere programma's hem kunnen
  plakken, en Plakken leest het klembord van het bureaublad.
- **Uit**: Navigator houdt een eigen, privé klembord bij, zoals DOS Navigator deed. Niets wat u kopieert verlaat
  Navigator. Het eigen plakken van uw terminal (Ctrl+Shift+V) haalt nog steeds binnen wat het klembord van het
  bureaublad bevat.

Navigator houdt altijd een eigen kopie bij van het laatste wat u hebt gekopieerd, hoe dit ook is ingesteld.

## Opmerkingen per terminal

Sommige terminals houden toetsen voor zichzelf voordat Navigator ze ooit ziet, en ze verschillen in of ze een
programma het klembord laten gebruiken.

| Terminal                                  | Houdt voor zichzelf                           | Laat Navigator het klembord gebruiken | Wat te doen                                       |
|-------------------------------------------|-----------------------------------------------|---------------------------------------|---------------------------------------------------|
| **Ghostty**                               | Ctrl+Ins, Shift+Ins, Shift+PgUp/PgDn/Home/End | Kopiëren: ja. Plakken: vraagt het u eerst | De toetsen ontbinden (zie hieronder)          |
| **xfce4-terminal, GNOME Terminal, Tilix** | Ctrl+Ins, Shift+Ins (niet te wijzigen)        | Nee                                   | Installeer een klembordprogramma; gebruik Ctrl+C/X/V |
| **PyCharm en andere JetBrains-terminals** | –                                             | Nee                                   | Installeer een klembordprogramma                  |

### Ghostty

Standaard gebruikt Ghostty **Ctrl+Ins** om zijn eigen selectie te kopiëren en **Shift+Ins** om de primaire selectie
te plakken, zodat die toetsen Navigator nooit bereiken. Het gebruikt ook Shift+PgUp, Shift+PgDn, Shift+Home en
Shift+End om te scrollen, die de editor nodig heeft om tekst te markeren. Voeg dit toe aan het configuratiebestand
van Ghostty en start Ghostty opnieuw (sluit elk venster; een nieuw tabblad is niet genoeg):

```
keybind = ctrl+insert=unbind
keybind = shift+insert=unbind
keybind = shift+page_up=unbind
keybind = shift+page_down=unbind
keybind = shift+home=unbind
keybind = shift+end=unbind
```

In Ghostty zelf kunt u nog steeds kopiëren en plakken met Ctrl+Shift+C en Ctrl+Shift+V.

Ghostty vraagt toestemming voordat een programma het klembord mag *lezen*. Als u geen klembordprogramma hebt
geïnstalleerd, wacht Navigator niet op uw antwoord en plakt het in plaats daarvan zijn eigen laatste kopie. Om
Navigator het klembord te laten lezen zonder te vragen, voegt u toe:

```
clipboard-read = allow
```

Om te zien welke toetsen Ghostty bindt, voert u `ghostty +list-keybinds --default` uit.

### xfce4-terminal, GNOME Terminal, Tilix

Deze terminals zijn allemaal gebouwd op dezelfde bibliotheek (VTE), die **Ctrl+Ins** (kopiëren) en **Shift+Ins** (de
primaire selectie plakken) zelf afhandelt. Er is geen instelling om deze toetsen terug te geven, dus gebruik in plaats
daarvan **Ctrl+C / Ctrl+X / Ctrl+V** (of Ctrl+Alt+C / X / V).

Ze negeren ook de verzoeken van een programma om het klembord te gebruiken, dus **een klembordprogramma is vereist**
om uit Navigator te kopiëren.

Open in **xfce4-terminal** ook *Edit > Preferences > Advanced* en zet **Disable all menu access keys** en **Disable
menu shortcut key** aan. Anders opent de terminal zijn eigen menu's bij Alt+E, Alt+F, Alt+V, Alt+T, Alt+B, Alt+H en
F10, die Navigator gebruikt. Dit heeft niets met het klembord te maken, maar het is het volgende waar u tegenaan zou
lopen.

### PyCharm en andere JetBrains-IDE's

De ingebouwde terminal negeert de verzoeken van een programma om het klembord te gebruiken, dus installeer een
klembordprogramma. Met *Systeemklembord gebruiken* uit werkt kopiëren en plakken binnen Navigator zonder zo'n
programma.

## Zonder klembordprogramma

Navigator werkt ook zonder geïnstalleerd klembordprogramma:

- Kopiëren en plakken **binnen Navigator** werken. Wanneer het klembord van het bureaublad niet kan worden gelezen,
  plakt Navigator zijn eigen laatste kopie. De eerste keer dat dit gebeurt, stelt een melding voor een
  klembordprogramma te installeren.
- Kopiëren **uit Navigator** naar andere programma's werkt alleen als uw terminal het verzoek aanvaardt (Ghostty doet
  dat; xfce4-terminal, GNOME Terminal en PyCharm niet).
- Plakken **in Navigator** vanuit andere programma's werkt altijd met de eigen plaktoets van uw terminal
  (Ctrl+Shift+V).

Het addertje is dat Plakken in Navigator dan kan plakken wat *u het laatst in Navigator hebt gekopieerd*, niet wat u
sindsdien in een ander programma hebt gekopieerd.

## Op een externe server via ssh

Wanneer u Navigator via ssh op een andere machine draait, draait Navigator *daar*, maar het klembord dat u wilt staat
op *uw* computer. Een klembordprogramma op de server kan op zichzelf niet helpen: de server heeft geen bureaublad, dus
`xclip` kan de tekst daar nergens kwijt. Er zijn drie manieren om de kloof te overbruggen, en u kunt er meer dan één
gebruiken.

**Kopiëren en plakken binnen Navigator werkt altijd**, wat u ook instelt. Wanneer het klembord op uw computer niet
bereikbaar is, plakt Navigator zijn eigen laatste kopie.

### Inplakken: de plaktoets van uw terminal

Het eigen plakken van uw terminal (meestal **Ctrl+Shift+V**, of via zijn menu) typt uw lokale klembord in de
ssh-sessie. Het vraagt geen instellingen en is de snelste manier om tekst van uw computer binnen te halen, omdat er
niets terug hoeft te reizen om hem op te halen. De eigen plaktoetsen van Navigator zijn alleen nodig voor tekst die u
binnen Navigator hebt gekopieerd.

### Uitkopiëren: uw terminal (OSC 52)

Navigator vraagt uw lokale terminal om gekopieerde tekst op uw klembord te zetten, met een terminalfunctie die OSC 52
heet. Het verzoek reist net als alle andere uitvoer over de ssh-verbinding, dus er is niets op de server voor nodig.
Of het werkt hangt af van uw **lokale** terminal:

| Terminal                                  | Uitkopiëren                                      |
|-------------------------------------------|--------------------------------------------------|
| Ghostty, WezTerm, foot                    | Werkt                                            |
| kitty                                     | Werkt (`clipboard_control` moet `write-clipboard` toestaan, wat het standaard doet) |
| Alacritty                                 | Werkt (`osc52` in `[terminal]` mag niet `Disabled` zijn) |
| xfce4-terminal, GNOME Terminal, Tilix     | Niet ondersteund; gebruik X11-forwarding (hieronder) |
| PyCharm en andere JetBrains-terminals     | Niet ondersteund                                 |

Om uw terminal zonder Navigator te testen, voert u dit uit op de server en plakt u daarna op uw computer:

```sh
printf '\e]52;c;%s\a' "$(printf hello | base64)"
```

Komt `hello` aan, dan werkt kopiëren uit Navigator ook. Zo niet, dan negeert uw terminal OSC 52.

OSC 52 kan het klembord ook *lezen*, maar de meeste terminals weigeren dat of vragen het u eerst, dus gebruik voor
inplakken de plaktoets van de terminal.

### Beide kanten op: X11-forwarding

ssh kan X11-verbindingen van de server terug naar uw computer doorgeven. De server krijgt dan een `DISPLAY` die naar
uw bureaublad leidt, en het klembordprogramma van Navigator op de server bereikt **uw** klembord, voor kopiëren en
voor plakken, wat uw terminal ook ondersteunt.

U hebt nodig:

- **Op uw computer**: een X-server. Elk X11-bureaublad heeft er een; onder Wayland doet XWayland het werk en deelt het
  klembord met Wayland-programma's.
- **Op de server**: `xclip` (of `xsel`) en `xauth` (`sudo apt install xclip xauth`, of `sudo dnf install xclip
  xorg-x11-xauth`), en `X11Forwarding yes` in `/etc/ssh/sshd_config`, wat de meeste distributies al instellen.
  Controleer het met `sudo sshd -T | grep -i x11forwarding`.

Maak dan verbinding met **`-Y`**:

```sh
ssh -Y user@server
```

De eerste keer ziet u misschien `/usr/bin/xauth: file /home/user/.Xauthority does not exist`. Dat is onschuldig:
`xauth` maakt het bestand aan en de melding komt niet terug. Om te controleren dat het werkt:

```sh
echo $DISPLAY                            # something like localhost:10.0
echo hello | xclip -selection clipboard  # then paste on your computer
```

Start Navigator vanuit diezelfde sessie, met *Systeemklembord gebruiken* aan. Om X11 elke keer door te geven wanneer
u met die server verbindt, voegt u dit toe aan `~/.ssh/config` op uw computer:

```
Host server
    ForwardX11 yes
    ForwardX11Trusted yes
```

Goed om te weten:

- **Beveiliging.** `-Y` vertrouwt de server uw X-sessie toe: een programma daar, of iedereen met root-rechten daar,
  kan uw toetsaanslagen, uw scherm en uw klembord lezen zolang u verbonden bent. Gebruik het alleen met servers die u
  vertrouwt. Gewone `-X` beperkt de server, maar de beperking kan `xclip` ook beletten uw klembord te lezen, zodat
  plakken misschien niet werkt.
- **Plakken heeft een korte vertraging.** Elke keer dat Navigator plakt, start het `xclip` op de server, dat uw
  klembord over het netwerk ophaalt. Een paar honderd milliseconden is normaal via internet. De plaktoets van uw
  terminal vermijdt die rondreis. Duurt het ophalen langer dan 2 seconden, dan geeft Navigator het op en plakt het
  zijn eigen laatste kopie.
- **Een kopie kan verdwijnen wanneer u de verbinding verbreekt.** `xclip` blijft gekopieerde tekst vanaf de server
  aanbieden, dus plak die ergens op uw computer voordat u uitlogt als u hem daarna nog nodig hebt.

### In tmux of screen

Laat **tmux** de OSC 52-kopieerverzoeken doorgeven aan uw terminal door dit toe te voegen aan `~/.tmux.conf`:

```
set -g set-clipboard on
```

X11-forwarding werkt in tmux zolang de tmux-sessie is gestart vanuit een ssh-sessie met forwarding. Een sessie die
eerder is aangemaakt, of opnieuw is gekoppeld vanuit een nieuwe verbinding, houdt de oude `DISPLAY`. Voer daar
`export DISPLAY=...` uit met de nieuwe waarde, of start Navigator in een nieuw tmux-venster.

Als een terminal rommel afdrukt wanneer u kopieert, kunt u de route via de terminal uitschakelen door Navigator te
starten met `NAVKIT_CLIPBOARD=off nav`.

## Problemen oplossen

**Kopiëren doet niets, of de tekst komt niet aan in andere programma's.**
Er is geen klembordprogramma geïnstalleerd, en uw terminal negeert het verzoek van Navigator. Installeer `xclip` of
`wl-clipboard` (zie [Snel aan de slag](#snel-aan-de-slag)).

**Plakken plakt oude tekst, niet wat ik net in een ander programma heb gekopieerd.**
Navigator kon het klembord van het bureaublad niet lezen en gebruikte zijn eigen laatste kopie. Installeer een
klembordprogramma. In Ghostty kunt u ook `clipboard-read = allow` instellen. Gebruik tot dan de plaktoets van uw
terminal (Ctrl+Shift+V).

**Shift+Ins plakt iets anders dan Ctrl+V.**
Uw terminal heeft Shift+Ins onderschept en de *primaire selectie* (de laatste tekst die u ergens hebt gemarkeerd)
geplakt in plaats van het klembord. Ontbind de toets in Ghostty zoals hierboven getoond. Gebruik in xfce4-terminal en
GNOME Terminal Ctrl+V.

**Een toets doet helemaal niets.**
Uw terminal of bureaublad houdt die toets waarschijnlijk voor zichzelf. Vanuit een checkout van de broncode van
Navigator kunt u zien wat er werkelijk aankomt:

```sh
./venv/bin/python tools/keyprobe.py
```

Druk op de toets. Wordt er niets afgedrukt, dan heeft de terminal hem gehouden. Druk twee keer op `q` om te stoppen.
Gebruik een andere van de hierboven genoemde toetsen, of bind uw eigen toets (volgende sectie).

**Via ssh komt gekopieerde tekst nooit op mijn computer aan.**
De server heeft geen bureaublad, en uw lokale terminal negeert OSC 52. Gebruik X11-forwarding (`ssh -Y`), of een
terminal die OSC 52 ondersteunt; zie [Op een externe server via ssh](#op-een-externe-server-via-ssh).

**Via ssh duurt plakken even.**
Met X11-forwarding haalt elke plakactie uw klembord over het netwerk op. Gebruik de plaktoets van uw terminal
(Ctrl+Shift+V) voor tekst van uw computer; die heeft de rondreis niet nodig.

**Het werkt in de ene terminal en niet in de andere.**
Dat is te verwachten. Zoek die terminal op in [Opmerkingen per terminal](#opmerkingen-per-terminal).

## De toetsen wijzigen

Elke toets kunt u zelf wijzigen in **Opties > Configuratie > Toetsenbindingen**, of in
`~/.config/navigator/keybindings.ini`. Een opdracht kan meerdere toetsen hebben, gescheiden door komma's:

```ini
clipboard_cut = shift+delete, ctrl+x, ctrl+alt+x
clipboard_copy = ctrl+insert, ctrl+c, ctrl+alt+c
clipboard_paste = shift+insert, ctrl+v, ctrl+alt+v
```

Een toets kan op dezelfde plek maar bij één opdracht horen. Om Ctrl+C in de editor aan iets anders te geven, neemt u
hem eerst weg bij `clipboard_copy`.

Navigator schrijft het bestand met al zijn standaardwaarden wanneer het voor het eerst start, en houdt wat daar staat.
Als uw bestand ouder is dan een wijziging van de standaardwaarden, houdt het uw oude toetsen. Kies de opdracht in het
dialoogvenster Toetsenbindingen en druk op **Standaard** om de nieuwe te nemen.
