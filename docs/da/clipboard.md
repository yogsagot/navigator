# Kopiér og indsæt i Navigator

Det er mindre enkelt, end det ser ud, at kopiere og indsætte i et terminalprogram. Navigator ejer ikke et vindue, så det
kan ikke tale direkte med dit skrivebords udklipsholder, som en grafisk editor kan. Det har to måder at nå den på:

- **Et lille udklipsholderprogram** installeret på din computer (`xclip` eller `xsel` på X11, `wl-clipboard` på
  Wayland). Navigator giver teksten til programmet, og programmet lægger den i udklipsholderen. Det er den pålidelige
  måde.
- **Din terminal.** Navigator kan bede terminalen om at lægge tekst i udklipsholderen eller om at læse den tilbage.
  Nogle terminaler gør det, nogle spørger dig først, og nogle ignorerer anmodningen helt.

Oven i det beholder terminaler nogle taster for sig selv, så en tast, der kopierer i én terminal, måske aldrig når
Navigator i en anden. Denne vejledning forklarer, hvad der virker hvor, og hvordan du indretter det, så det hele bare
virker.

## Kom hurtigt i gang

1. **Installér et udklipsholderprogram.** Find ud af, hvilken slags skrivebordssession du kører:

   ```sh
   echo $XDG_SESSION_TYPE
   ```

   Installér derefter programmet til den:

   | Session   | Debian, Ubuntu, Mint          | Fedora                         |
   |-----------|-------------------------------|--------------------------------|
   | `x11`     | `sudo apt install xclip`      | `sudo dnf install xclip`       |
   | `wayland` | `sudo apt install wl-clipboard` | `sudo dnf install wl-clipboard` |

   `xsel` virker lige så godt som `xclip`; du behøver kun ét af dem.

2. **Brug Ctrl+C, Ctrl+X og Ctrl+V i editoren.** De virker i hver terminal, der indtil nu er afprøvet.

3. **Hvis du bruger Ghostty**, så tilføj disse linjer til `~/.config/ghostty/config` (eller `config.ghostty`) og
   genstart Ghostty:

   ```
   keybind = ctrl+insert=unbind
   keybind = shift+insert=unbind
   ```

Det er alt, hvad de fleste har brug for. Resten af denne vejledning er detaljerne bag. Kører du Navigator på en server
over ssh? Se [På en fjernserver over ssh](#på-en-fjernserver-over-ssh).

## Taster

Tasterne afhænger af, hvor du er i Navigator.

### I editoren (F4)

| For at                                     | Tryk på                             |
|--------------------------------------------|-------------------------------------|
| Kopiere                                    | **Ctrl+C**, Ctrl+Ins eller Ctrl+Alt+C |
| Klippe                                     | **Ctrl+X**, Shift+Del eller Ctrl+Alt+X |
| Indsætte                                   | **Ctrl+V**, Shift+Ins eller Ctrl+Alt+V |
| Slette den markerede blok uden at kopiere den | Ctrl+Del                         |

Alle fire står også øverst i menuen **Editor** (på menulinjen, mens en editor er aktiv).

Kopiér og Klip virker på den markerede blok. For at markere en blok skal du holde Shift nede, mens du flytter
markøren, eller trække med musen.

Der er tre sæt taster, fordi intet enkelt sæt virker overalt:

- **Ctrl+Ins / Shift+Del / Shift+Ins** er de oprindelige DOS Navigator-taster. Nogle terminaler beholder Ctrl+Ins og
  Shift+Ins for sig selv (se [Noter om terminaler](#noter-om-terminaler)).
- **Ctrl+C / Ctrl+X / Ctrl+V** er de taster, hvert andet program bruger.
- **Ctrl+Alt+C / Ctrl+Alt+X / Ctrl+Alt+V** er et reservesæt, hvis din terminal eller dit skrivebord tager de to andre.

> **Kommer du fra DOS Navigator?** Dens editor brugte Ctrl+C, Ctrl+X og Ctrl+V til Page Down, markør ned og
> skiftet mellem indsæt og overskriv (WordStar-taster). Navigator bruger dem i stedet til udklipsholderen. PgDn, Down
> og Ins gør stadig de ting. De øvrige WordStar-taster (Ctrl+K…, Ctrl+Q…, Ctrl+E, Ctrl+S og så videre) er heller ikke
> bundet som standard; indlæs `keybindings_wordstar.ini` fra Valg > Konfiguration > Tastebindinger > Indlæs for at få
> dem tilbage, eller `keybindings_dn151.ini` for også at få DN's Ctrl+C/X/V.

### I dialogboksenes inputlinjer og på kommandolinjen

| For at   | Tryk på                                                                                              |
|----------|------------------------------------------------------------------------------------------------------|
| Kopiere  | Ctrl+Ins: kopierer markeringen, eller hele linjen, hvis intet er markeret. Ctrl+C kopierer en markering. |
| Klippe   | Shift+Del                                                                                            |
| Indsætte | Shift+Ins eller Ctrl+V                                                                               |

For at markere tekst i en linje skal du holde Shift nede og flytte markøren eller trække med musen.

På kommandolinjen under panelerne **går Ctrl+E og Ctrl+X tilbage og frem i kommandohistorikken**, så Ctrl+X klipper
ikke der.

### I konsollen (Ctrl+O)

Markér tekst ved at trække med musen, eller dobbeltklik på et ord. Derefter:

| For at   | Tryk på                                                                 |
|----------|-------------------------------------------------------------------------|
| Kopiere  | Ctrl+Ins, eller Ctrl+C, når intet program kører                         |
| Indsætte | Din terminals egen indsæt-tast (som regel Ctrl+Shift+V), eller et midterklik |

Når et program kører i konsollen, går Ctrl+C til det program (som regel for at stoppe det), som man kunne vente. Tekst,
du indsætter, går også til det kørende program.

### Andre måder at kopiere på

- **Lommeregner**: knappen *Kopiér* (Classic) og *Lommeregner > Kopiér* (hver visning) lægger resultatet i
  udklipsholderen.
- **Skærmfanger** (Alt+Shift+Ins): flyt og tilpas området med piletasterne og Shift+piletasterne, og tryk derefter på
  Enter for at kopiere den del af skærmen som tekst -- eller træk området ud med musen, og det kopieres, når du slipper.
  Esc eller et højreklik forlader den uden at kopiere.
- **Kolonnesum** (Alt+Ins i editoren, med lodrette blokke slået til): lægger tallene i den markerede kolonne sammen og
  lægger summen i udklipsholderen.

## Musen og det primære valg

På Linux er der i virkeligheden to udklipsholdere:

- **udklipsholderen**, som Kopiér fylder, og Indsæt læser;
- det **primære valg**, som fyldes blot ved at markere tekst og indsættes med den midterste museknap.

Navigator følger samme konvention. Når du trækker over tekst i editoren, konsollen eller en inputlinje, bliver den det
primære valg, og et **midterklik** indsætter det primære valg. Et **dobbeltklik** markerer et ord.

Fordi Navigator selv bruger musen, er din terminals egen musemarkering uden for rækkevidde, mens Navigator kører. For
alligevel at bruge den (for at markere tekst på terminalens måde eller nå dens højreklikmenu) skal du **holde Shift
nede**, mens du trækker eller klikker. Det virker i de fleste terminaler.

## Din terminals egen indsættelse

Din terminal har sin egen indsæt-tast, som regel **Ctrl+Shift+V**, og et punkt Indsæt i sin menu. Den indsættelse
udføres af terminalen: den skriver skrivebordets udklipsholder ind i Navigator, som om du havde tastet den. Den virker,
uanset hvilke indstillinger Navigator har, og om et udklipsholderprogram er installeret eller ej.

Derfor kan det gå fint at indsætte tekst, der er kopieret i et andet program, mens det ikke lykkes at kopiere *ud af*
Navigator: den første retning er terminalens opgave, den anden er Navigators.

## Indstillingen "Brug systemets udklipsholder"

**Valg > Konfiguration > Systemindstillinger > Brug systemets udklipsholder**

- **Til** (standard): Kopiér lægger tekst i dit skrivebords udklipsholder, så andre programmer kan indsætte den, og
  Indsæt læser skrivebordets udklipsholder.
- **Fra**: Navigator har sin egen private udklipsholder, som DOS Navigator havde. Intet, du kopierer, forlader
  Navigator. Din terminals egen indsættelse (Ctrl+Shift+V) bringer stadig det ind, som skrivebordets udklipsholder
  rummer.

Navigator beholder altid sin egen kopi af det sidste, du kopierede, uanset hvordan dette er indstillet.

## Noter om terminaler

Nogle terminaler beholder taster for sig selv, før Navigator overhovedet ser dem, og de er forskellige med hensyn til,
om de lader et program bruge udklipsholderen.

| Terminal                                  | Tager for sig selv                            | Lader Navigator bruge udklipsholderen | Hvad du skal gøre                        |
|-------------------------------------------|-----------------------------------------------|----------------------------------|------------------------------------------|
| **Ghostty**                               | Ctrl+Ins, Shift+Ins, Shift+PgUp/PgDn/Home/End | Kopiér: ja. Indsæt: spørger dig først | Fjern bindingerne (nedenfor)        |
| **xfce4-terminal, GNOME Terminal, Tilix** | Ctrl+Ins, Shift+Ins (kan ikke ændres)         | Nej                              | Installér et udklipsholderprogram; brug Ctrl+C/X/V |
| **PyCharm og andre JetBrains-terminaler** | –                                             | Nej                              | Installér et udklipsholderprogram        |

### Ghostty

Som standard bruger Ghostty **Ctrl+Ins** til at kopiere sin egen markering og **Shift+Ins** til at indsætte det
primære valg, så de taster når aldrig Navigator. Den bruger også Shift+PgUp, Shift+PgDn, Shift+Home og Shift+End til
at rulle, hvilket editoren har brug for til at markere tekst. Tilføj dette til Ghostty's konfigurationsfil, og genstart
Ghostty (luk hvert vindue; en ny fane er ikke nok):

```
keybind = ctrl+insert=unbind
keybind = shift+insert=unbind
keybind = shift+page_up=unbind
keybind = shift+page_down=unbind
keybind = shift+home=unbind
keybind = shift+end=unbind
```

Du kan stadig kopiere og indsætte i selve Ghostty med Ctrl+Shift+C og Ctrl+Shift+V.

Ghostty beder om tilladelse, før et program må *læse* udklipsholderen. Har du intet udklipsholderprogram installeret,
venter Navigator ikke på dit svar og indsætter i stedet sin egen sidste kopi. For at lade Navigator læse
udklipsholderen uden at spørge skal du tilføje:

```
clipboard-read = allow
```

For at se, hvilke taster Ghostty binder, kør `ghostty +list-keybinds --default`.

### xfce4-terminal, GNOME Terminal, Tilix

Disse terminaler er alle bygget på det samme bibliotek (VTE), som selv håndterer **Ctrl+Ins** (kopiér) og **Shift+Ins**
(indsæt det primære valg). Der er ingen indstilling, der giver disse taster tilbage, så brug **Ctrl+C / Ctrl+X /
Ctrl+V** (eller Ctrl+Alt+C / X / V) i stedet.

De ignorerer også et programs anmodninger om at bruge udklipsholderen, så **et udklipsholderprogram er nødvendigt** for
at kopiere ud af Navigator.

I **xfce4-terminal** skal du også åbne *Edit > Preferences > Advanced* og slå **Disable all menu access keys** og
**Disable menu shortcut key** til. Ellers åbner terminalen sine egne menuer ved Alt+E, Alt+F, Alt+V, Alt+T, Alt+B,
Alt+H og F10, som Navigator bruger. Det har intet med udklipsholderen at gøre, men det er det næste, du ville løbe
ind i.

### PyCharm og andre JetBrains-IDE'er

Den indbyggede terminal ignorerer et programs anmodninger om at bruge udklipsholderen, så installér et
udklipsholderprogram. Med *Brug systemets udklipsholder* slået fra virker kopiering og indsættelse inde i Navigator
uden.

## Uden et udklipsholderprogram

Navigator virker stadig uden et installeret udklipsholderprogram:

- Kopiering og indsættelse **inde i Navigator** virker. Når skrivebordets udklipsholder ikke kan læses, indsætter
  Navigator sin egen sidste kopi. Første gang det sker, foreslår en meddelelse at installere et
  udklipsholderprogram.
- Kopiering **ud af Navigator** til andre programmer virker kun, hvis din terminal accepterer anmodningen (Ghostty gør;
  xfce4-terminal, GNOME Terminal og PyCharm gør ikke).
- Indsættelse **i Navigator** fra andre programmer virker altid med din terminals egen indsæt-tast (Ctrl+Shift+V).

Hagen er, at Navigators Indsæt da kan indsætte det, *du sidst kopierede i Navigator*, ikke det, du har kopieret i et
andet program siden.

## På en fjernserver over ssh

Når du kører Navigator på en anden maskine over ssh, kører Navigator *dér*, men den udklipsholder, du vil have, er på
*din* computer. Et udklipsholderprogram på serveren kan ikke hjælpe alene: serveren har intet skrivebord, så `xclip` dér
har ingen steder at lægge teksten. Der er tre måder at bygge bro over kløften, og du kan bruge flere af dem.

**Kopiering og indsættelse inde i Navigator virker altid**, uanset hvad du sætter op. Når udklipsholderen på din
computer ikke kan nås, indsætter Navigator sin egen sidste kopi.

### Indsættelse: din terminals indsæt-tast

Din terminals egen indsættelse (som regel **Ctrl+Shift+V**, eller dens menu) skriver din lokale udklipsholder ind i
ssh-sessionen. Den kræver ingen opsætning og er den hurtigste måde at hente tekst ind fra din computer, da intet skal
rejse tilbage for at hente den. Navigators egne indsæt-taster er kun nødvendige til tekst, du har kopieret inde i
Navigator.

### Kopiering ud: din terminal (OSC 52)

Navigator beder din lokale terminal om at lægge kopieret tekst i din udklipsholder ved hjælp af en terminalfunktion,
der hedder OSC 52. Anmodningen rejser ned ad ssh-forbindelsen som ethvert andet output, så den kræver intet på
serveren. Om det virker, afhænger af din **lokale** terminal:

| Terminal                                  | Kopiering ud                                     |
|-------------------------------------------|--------------------------------------------------|
| Ghostty, WezTerm, foot                    | Virker                                           |
| kitty                                     | Virker (`clipboard_control` skal tillade `write-clipboard`, som den gør som standard) |
| Alacritty                                 | Virker (`osc52` i `[terminal]` må ikke være `Disabled`) |
| xfce4-terminal, GNOME Terminal, Tilix     | Understøttes ikke; brug X11-videresendelse (nedenfor) |
| PyCharm og andre JetBrains-terminaler     | Understøttes ikke                                |

For at afprøve din terminal uden Navigator skal du køre dette på serveren og derefter indsætte på din computer:

```sh
printf '\e]52;c;%s\a' "$(printf hello | base64)"
```

Hvis `hello` ankommer, virker kopiering ud af Navigator også. Hvis ikke, ignorerer din terminal OSC 52.

OSC 52 kan også *læse* udklipsholderen, men de fleste terminaler afviser eller spørger dig først, så brug terminalens
indsæt-tast til at indsætte.

### Begge veje: X11-videresendelse

ssh kan føre X11-forbindelser fra serveren tilbage til din computer. Serveren får da en `DISPLAY`, der fører til dit
skrivebord, og Navigators udklipsholderprogram på serveren når **din** udklipsholder, både til kopiering og
indsættelse, uanset hvad din terminal understøtter.

Du skal bruge:

- **På din computer**: en X-server. Ethvert X11-skrivebord har en; på Wayland klarer XWayland opgaven og deler
  udklipsholderen med Wayland-programmer.
- **På serveren**: `xclip` (eller `xsel`) og `xauth` (`sudo apt install xclip xauth`, eller `sudo dnf install xclip
  xorg-x11-xauth`), og `X11Forwarding yes` i `/etc/ssh/sshd_config`, som de fleste distributioner allerede sætter.
  Tjek med `sudo sshd -T | grep -i x11forwarding`.

Opret derefter forbindelse med **`-Y`**:

```sh
ssh -Y user@server
```

Første gang kan du se `/usr/bin/xauth: file /home/user/.Xauthority does not exist`. Det er harmløst: `xauth` opretter
filen, og meddelelsen kommer ikke igen. For at tjekke, at det virker:

```sh
echo $DISPLAY                            # something like localhost:10.0
echo hello | xclip -selection clipboard  # then paste on your computer
```

Start Navigator fra den samme session, med *Brug systemets udklipsholder* slået til. For at videresende X11 hver gang
du forbinder til den server, skal du tilføje dette til `~/.ssh/config` på din computer:

```
Host server
    ForwardX11 yes
    ForwardX11Trusted yes
```

Ting, du bør vide:

- **Sikkerhed.** `-Y` giver serveren tillid til din X-session: et program på den, eller enhver med root dér, kan læse
  dine tastetryk, din skærm og din udklipsholder, mens du er forbundet. Brug det kun med servere, du stoler på. Almindelig
  `-X` begrænser serveren, men begrænsningen kan også forhindre `xclip` i at læse din udklipsholder, så indsættelse
  virker måske ikke.
- **Indsættelse har en kort forsinkelse.** Hver indsættelse i Navigator starter `xclip` på serveren, som henter din
  udklipsholder over netværket. Nogle hundrede millisekunder er normalt over internettet. Din terminals indsæt-tast
  undgår turen. Hvis hentningen tager mere end 2 sekunder, giver Navigator op og indsætter sin egen sidste kopi.
- **En kopi kan forsvinde, når du afbryder forbindelsen.** `xclip` bliver ved med at udlevere kopieret tekst fra
  serveren, så indsæt den et sted på din computer, før du logger ud, hvis du får brug for den bagefter.

### I tmux eller screen

Inde i **tmux** skal du lade tmux give OSC 52-kopieringsanmodningerne videre til din terminal ved at tilføje dette til
`~/.tmux.conf`:

```
set -g set-clipboard on
```

X11-videresendelse virker i tmux, så længe tmux-sessionen blev startet fra en ssh-session med videresendelse. En
session, der blev oprettet tidligere, eller som tilknyttes igen fra en ny forbindelse, beholder den gamle `DISPLAY`.
Kør `export DISPLAY=...` med den nye værdi dér, eller start Navigator i et nyt tmux-vindue.

Hvis en terminal udskriver volapyk, når du kopierer, kan du slå terminalvejen fra ved at starte Navigator med
`NAVKIT_CLIPBOARD=off nav`.

## Fejlfinding

**Kopiér gør ingenting, eller teksten ankommer ikke i andre programmer.**
Intet udklipsholderprogram er installeret, og din terminal ignorerer Navigators anmodning. Installér `xclip` eller
`wl-clipboard` (se [Kom hurtigt i gang](#kom-hurtigt-i-gang)).

**Indsæt indsætter gammel tekst, ikke det, jeg lige har kopieret i et andet program.**
Navigator kunne ikke læse skrivebordets udklipsholder og brugte sin egen sidste kopi. Installér et
udklipsholderprogram. I Ghostty kan du også sætte `clipboard-read = allow`. Indtil da skal du bruge din terminals
indsæt-tast (Ctrl+Shift+V).

**Shift+Ins indsætter noget andet end Ctrl+V.**
Din terminal fangede Shift+Ins og indsatte i stedet det *primære valg* (den sidste tekst, du fremhævede et hvilket som
helst sted) frem for udklipsholderen. I Ghostty skal du fjerne bindingen som vist ovenfor. I xfce4-terminal og GNOME
Terminal skal du bruge Ctrl+V.

**En tast gør slet ingenting.**
Din terminal eller dit skrivebord beholder sandsynligvis den tast. Fra et checkout af Navigators kildekode kan du se, hvad
der faktisk ankommer:

```sh
./venv/bin/python tools/keyprobe.py
```

Tryk på tasten. Hvis intet udskrives, beholdt terminalen den. Tryk på `q` to gange for at afslutte. Brug en anden af
tasterne på listen ovenfor, eller bind din egen (næste afsnit).

**Over ssh når kopieret tekst aldrig min computer.**
Serveren har intet skrivebord, og din lokale terminal ignorerer OSC 52. Brug X11-videresendelse (`ssh -Y`) eller en
terminal, der understøtter OSC 52; se [På en fjernserver over ssh](#på-en-fjernserver-over-ssh).

**Over ssh tager indsættelse et øjeblik.**
Med X11-videresendelse henter hver indsættelse din udklipsholder over netværket. Brug din terminals indsæt-tast
(Ctrl+Shift+V) til tekst fra din computer; den behøver ikke turen.

**Det virker i én terminal og ikke i en anden.**
Det er forventeligt. Tjek den terminal under [Noter om terminaler](#noter-om-terminaler).

## Ændring af tasterne

Hver tast kan du selv ændre i **Valg > Konfiguration > Tastebindinger** eller i `~/.config/navigator/keybindings.ini`.
En kommando kan have flere taster, adskilt af kommaer:

```ini
clipboard_cut = shift+delete, ctrl+x, ctrl+alt+x
clipboard_copy = ctrl+insert, ctrl+c, ctrl+alt+c
clipboard_paste = shift+insert, ctrl+v, ctrl+alt+v
```

En tast kan kun høre til én kommando samme sted. For at give Ctrl+C til noget andet i editoren skal du først tage den
fra `clipboard_copy`.

Navigator skriver filen med alle sine standardværdier, første gang det starter, og beholder det, der står der. Er din
fil ældre end en ændring af standardværdierne, beholder den dine gamle taster. Vælg kommandoen i dialogboksen
Tastebindinger, og tryk på **Standard** for at få de nye.
