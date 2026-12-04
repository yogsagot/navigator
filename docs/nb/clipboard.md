# Kopiering og liming i Navigator

Kopiering og liming i et terminalprogram er mindre enkelt enn det ser ut. Navigator eier ikke et vindu, så det kan
ikke snakke direkte med skrivebordets utklippstavle slik et grafisk redigeringsprogram kan. Det har to måter å nå den
på:

- **Et lite utklippstavleverktøy** installert på datamaskinen (`xclip` eller `xsel` på X11, `wl-clipboard` på
  Wayland). Navigator gir teksten til verktøyet, og verktøyet legger den på utklippstavlen. Dette er den pålitelige
  måten.
- **Terminalen din.** Navigator kan be terminalen om å legge tekst på utklippstavlen, eller lese den tilbake. Noen
  terminaler gjør dette, noen spør deg først, og noen ignorerer forespørselen helt.

På toppen av dette beholder terminaler noen taster for seg selv, så en tast som kopierer i én terminal, kommer kanskje
aldri fram til Navigator i en annen. Denne veiledningen forklarer hva som fungerer hvor, og hvordan du setter opp alt
slik at det bare virker.

## Kom i gang

1. **Installer et utklippstavleverktøy.** Finn ut hva slags skrivebordsøkt du kjører:

   ```sh
   echo $XDG_SESSION_TYPE
   ```

   Installer deretter verktøyet for den:

   | Økt       | Debian, Ubuntu, Mint          | Fedora                         |
   |-----------|-------------------------------|--------------------------------|
   | `x11`     | `sudo apt install xclip`      | `sudo dnf install xclip`       |
   | `wayland` | `sudo apt install wl-clipboard` | `sudo dnf install wl-clipboard` |

   `xsel` fungerer like bra som `xclip`; du trenger bare ett av dem.

2. **Bruk Ctrl+C, Ctrl+X og Ctrl+V i redigereren.** De virker i alle terminaler som er prøvd så langt.

3. **Hvis du bruker Ghostty**, legg til disse linjene i `~/.config/ghostty/config` (eller `config.ghostty`) og start
   Ghostty på nytt:

   ```
   keybind = ctrl+insert=unbind
   keybind = shift+insert=unbind
   ```

Det er alt de fleste trenger. Resten av veiledningen er detaljene bak. Kjører du Navigator på en tjener over ssh? Se
[På en ekstern tjener over ssh](#på-en-ekstern-tjener-over-ssh).

## Taster

Tastene avhenger av hvor du er i Navigator.

### I redigereren (F4)

| For å                                      | Trykk                               |
|--------------------------------------------|-------------------------------------|
| Kopiere                                    | **Ctrl+C**, Ctrl+Ins eller Ctrl+Alt+C |
| Klippe ut                                  | **Ctrl+X**, Shift+Del eller Ctrl+Alt+X |
| Lime inn                                   | **Ctrl+V**, Shift+Ins eller Ctrl+Alt+V |
| Slette den merkede blokken uten å kopiere den | Ctrl+Del                         |

Alle fire står også øverst i menyen **Redigerer** (på menylinjen mens en redigerer er aktiv).

Kopier og Klipp ut virker på den merkede blokken. Du merker en blokk ved å holde nede Shift mens du flytter markøren,
eller ved å dra med musen.

Det finnes tre sett taster fordi ikke noe enkelt sett virker overalt:

- **Ctrl+Ins / Shift+Del / Shift+Ins** er de opprinnelige DOS Navigator-tastene. Noen terminaler beholder Ctrl+Ins og
  Shift+Ins for seg selv (se [Merknader om terminaler](#merknader-om-terminaler)).
- **Ctrl+C / Ctrl+X / Ctrl+V** er tastene alle andre programmer bruker.
- **Ctrl+Alt+C / Ctrl+Alt+X / Ctrl+Alt+V** er et reservesett, i tilfelle terminalen eller skrivebordet ditt tar de to
  andre.

> **Kommer du fra DOS Navigator?** Redigereren der brukte Ctrl+C, Ctrl+X og Ctrl+V til Page Down, markør ned og
> veksling mellom innsetting og overskriving (WordStar-taster). Navigator bruker dem til utklippstavlen i stedet.
> PgDn, Down og Ins gjør fortsatt de oppgavene. De andre WordStar-tastene (Ctrl+K…, Ctrl+Q…, Ctrl+E, Ctrl+S og så
> videre) er heller ikke bundet som standard; last inn `keybindings_wordstar.ini` fra Alternativer > Konfigurasjon >
> Tastebindinger > Last inn for å få dem tilbake, eller `keybindings_dn151.ini` for å få DNs Ctrl+C/X/V også.

### I inndatalinjer i dialoger og på kommandolinjen

| For å  | Trykk                                                                                                |
|--------|------------------------------------------------------------------------------------------------------|
| Kopiere | Ctrl+Ins: kopierer markeringen, eller hele linjen hvis ingenting er markert. Ctrl+C kopierer en markering. |
| Klippe ut | Shift+Del                                                                                          |
| Lime inn | Shift+Ins eller Ctrl+V                                                                            |

For å markere tekst i en linje holder du nede Shift og flytter markøren, eller drar med musen.

På kommandolinjen under panelene **går Ctrl+E og Ctrl+X bakover og framover i kommandohistorikken**, så Ctrl+X klipper
ikke ut der.

### I konsollet (Ctrl+O)

Marker tekst ved å dra med musen, eller dobbeltklikk på et ord. Deretter:

| For å   | Trykk                                                                   |
|---------|-------------------------------------------------------------------------|
| Kopiere | Ctrl+Ins, eller Ctrl+C når ingen program kjører                         |
| Lime inn | Terminalens egen limtast (vanligvis Ctrl+Shift+V), eller et midtklikk  |

Når et program kjører i konsollet, går Ctrl+C til programmet (vanligvis for å stoppe det), som du skulle vente. Tekst
du limer inn, går også til programmet som kjører.

### Andre måter å kopiere på

- **Kalkulator**: knappen *Kopier* (Classic) og *Kalkulator > Kopier* (alle utseender) legger resultatet på
  utklippstavlen.
- **Skjermfanger** (Alt+Shift+Ins): flytt og endre størrelsen på området med piltastene og Shift+piltastene, og trykk
  deretter Enter for å kopiere den delen av skjermen som tekst -- eller dra området ut med musen, så kopieres det når
  du slipper. Esc eller et høyreklikk går ut uten å kopiere.
- **Kolonnesum** (Alt+Ins i redigereren, med vertikale blokker på): summerer tallene i den merkede kolonnen og legger
  summen på utklippstavlen.

## Musen og primærmarkeringen

På Linux finnes det egentlig to utklippstavler:

- **utklippstavlen**, som fylles av Kopier og leses av Lim inn;
- **primærmarkeringen**, som fylles bare ved å markere tekst og limes inn med midtre museknapp.

Navigator følger samme konvensjon. Når du drar over tekst i redigereren, konsollet eller en inndatalinje, blir den
primærmarkeringen, og et **midtklikk** limer inn primærmarkeringen. Et **dobbeltklikk** markerer et ord.

Siden Navigator bruker musen selv, er terminalens egen musemarkering utilgjengelig mens Navigator kjører. For å bruke
den likevel (for å markere tekst på terminalens måte, eller for å nå høyreklikkmenyen) **holder du nede Shift** mens du
drar eller klikker. Det virker i de fleste terminaler.

## Terminalens egen liming

Terminalen din har sin egen limtast, vanligvis **Ctrl+Shift+V**, og et Lim inn-valg i menyen sin. Den limingen gjøres
av terminalen: den taster skrivebordets utklippstavle inn i Navigator som om du hadde tastet den selv. Den virker
uansett hvordan Navigator er innstilt og om et utklippstavleverktøy er installert eller ikke.

Derfor kan liming av tekst kopiert i et annet program fungere helt fint mens kopiering *ut av* Navigator ikke gjør det:
den første retningen er terminalens jobb, den andre er Navigators.

## Innstillingen «Bruk systemets utklippstavle»

**Alternativer > Konfigurasjon > Systeminnstillinger > Bruk systemets utklippstavle**

- **På** (standard): Kopier legger tekst på skrivebordets utklippstavle, så andre programmer kan lime den inn, og Lim
  inn leser skrivebordets utklippstavle.
- **Av**: Navigator har en egen privat utklippstavle, slik DOS Navigator hadde. Ingenting du kopierer forlater
  Navigator. Terminalens egen liming (Ctrl+Shift+V) henter fortsatt inn det skrivebordets utklippstavle inneholder.

Navigator beholder alltid sin egen kopi av det siste du kopierte, uansett hvordan dette er satt.

## Merknader om terminaler

Noen terminaler beholder taster for seg selv før Navigator ser dem, og de er ulike når det gjelder om de lar et program
bruke utklippstavlen.

| Terminal                                  | Tar for seg selv                              | Lar Navigator bruke utklippstavlen | Hva du kan gjøre                        |
|-------------------------------------------|-----------------------------------------------|----------------------------------|------------------------------------------|
| **Ghostty**                               | Ctrl+Ins, Shift+Ins, Shift+PgUp/PgDn/Home/End | Kopiere: ja. Lime inn: spør deg først | Fjern bindingene (nedenfor)          |
| **xfce4-terminal, GNOME Terminal, Tilix** | Ctrl+Ins, Shift+Ins (kan ikke endres)         | Nei                              | Installer et utklippstavleverktøy; bruk Ctrl+C/X/V |
| **PyCharm og andre JetBrains-terminaler** | –                                             | Nei                              | Installer et utklippstavleverktøy        |

### Ghostty

Som standard bruker Ghostty **Ctrl+Ins** til å kopiere sin egen markering og **Shift+Ins** til å lime inn
primærmarkeringen, så de tastene når aldri fram til Navigator. Den bruker også Shift+PgUp, Shift+PgDn, Shift+Home og
Shift+End til å rulle, noe redigereren trenger for å merke tekst. Legg dette til i Ghostty-konfigurasjonsfilen og
start Ghostty på nytt (lukk alle vinduer; en ny fane er ikke nok):

```
keybind = ctrl+insert=unbind
keybind = shift+insert=unbind
keybind = shift+page_up=unbind
keybind = shift+page_down=unbind
keybind = shift+home=unbind
keybind = shift+end=unbind
```

Du kan fortsatt kopiere og lime inn i Ghostty selv med Ctrl+Shift+C og Ctrl+Shift+V.

Ghostty ber om tillatelse før et program får *lese* utklippstavlen. Hvis du ikke har noe utklippstavleverktøy
installert, venter ikke Navigator på svaret ditt, men limer inn sin egen siste kopi. For å la Navigator lese
utklippstavlen uten å spørre, legg til:

```
clipboard-read = allow
```

For å se hvilke taster Ghostty binder, kjør `ghostty +list-keybinds --default`.

### xfce4-terminal, GNOME Terminal, Tilix

Disse terminalene er alle bygd på samme bibliotek (VTE), som håndterer **Ctrl+Ins** (kopier) og **Shift+Ins** (lim
inn primærmarkeringen) selv. Det finnes ingen innstilling for å gi disse tastene tilbake, så bruk **Ctrl+C / Ctrl+X /
Ctrl+V** (eller Ctrl+Alt+C / X / V) i stedet.

De ignorerer også et programs forespørsler om å bruke utklippstavlen, så **et utklippstavleverktøy er nødvendig** for å
kopiere ut av Navigator.

I **xfce4-terminal** åpner du i tillegg *Edit > Preferences > Advanced* og slår på **Disable all menu access keys** og
**Disable menu shortcut key**. Ellers åpner terminalen sine egne menyer på Alt+E, Alt+F, Alt+V, Alt+T, Alt+B, Alt+H
og F10, som Navigator bruker. Dette har ikke noe med utklippstavlen å gjøre, men det er det neste du ville støtt på.

### PyCharm og andre JetBrains-IDE-er

Den innebygde terminalen ignorerer et programs forespørsler om å bruke utklippstavlen, så installer et
utklippstavleverktøy. Med *Bruk systemets utklippstavle* av fungerer kopiering og liming inni Navigator uten.

## Uten utklippstavleverktøy

Navigator fungerer fortsatt uten et utklippstavleverktøy:

- Kopiering og liming **inni Navigator** virker. Når skrivebordets utklippstavle ikke kan leses, limer Navigator inn
  sin egen siste kopi. Første gang dette skjer, foreslår en melding å installere et utklippstavleverktøy.
- Kopiering **ut av Navigator** til andre programmer virker bare hvis terminalen godtar forespørselen (Ghostty gjør
  det; xfce4-terminal, GNOME Terminal og PyCharm gjør det ikke).
- Liming **inn i Navigator** fra andre programmer virker alltid med terminalens egen limtast (Ctrl+Shift+V).

Haken er at Navigators Lim inn da kan lime inn det *du sist kopierte i Navigator*, ikke det du har kopiert i et annet
program siden.

## På en ekstern tjener over ssh

Når du kjører Navigator på en annen maskin over ssh, kjører Navigator *der*, men utklippstavlen du vil ha, er på
*din* datamaskin. Et utklippstavleverktøy på tjeneren kan ikke hjelpe alene: tjeneren har ikke noe skrivebord, så
`xclip` der har ingen steder å legge teksten. Det finnes tre måter å slå bro over gapet på, og du kan bruke flere av
dem.

**Kopiering og liming inni Navigator virker alltid**, uansett hva du setter opp. Når utklippstavlen på datamaskinen
din ikke kan nås, limer Navigator inn sin egen siste kopi.

### Inn: terminalens limtast

Terminalens egen liming (vanligvis **Ctrl+Shift+V**, eller menyen) taster den lokale utklippstavlen din inn i
ssh-økten. Den trenger ikke noe oppsett og er den raskeste måten å hente tekst inn fra datamaskinen din, siden ingenting
må reise tilbake for å hente den. Navigators egne limtaster trengs bare for tekst du kopierte inni Navigator.

### Ut: terminalen (OSC 52)

Navigator ber den lokale terminalen din om å legge kopiert tekst på utklippstavlen din, ved hjelp av en
terminalfunksjon som heter OSC 52. Forespørselen går nedover ssh-forbindelsen som all annen utskrift, så den trenger
ingenting på tjeneren. Om det virker, avhenger av din **lokale** terminal:

| Terminal                                  | Kopiere ut                                       |
|-------------------------------------------|--------------------------------------------------|
| Ghostty, WezTerm, foot                    | Virker                                           |
| kitty                                     | Virker (`clipboard_control` må tillate `write-clipboard`, som den gjør som standard) |
| Alacritty                                 | Virker (`osc52` i `[terminal]` må ikke være `Disabled`) |
| xfce4-terminal, GNOME Terminal, Tilix     | Støttes ikke; bruk X11-videresending (nedenfor)  |
| PyCharm og andre JetBrains-terminaler     | Støttes ikke                                     |

For å teste terminalen din uten Navigator, kjør dette på tjeneren og lim deretter inn på datamaskinen din:

```sh
printf '\e]52;c;%s\a' "$(printf hello | base64)"
```

Hvis `hello` kommer fram, virker kopiering ut av Navigator også. Hvis ikke, ignorerer terminalen din OSC 52.

OSC 52 kan også *lese* utklippstavlen, men de fleste terminaler nekter eller spør deg først, så for å lime inn bruker du
terminalens limtast.

### Begge veier: X11-videresending

ssh kan bære X11-forbindelser fra tjeneren tilbake til datamaskinen din. Tjeneren får da en `DISPLAY` som leder til
skrivebordet ditt, og Navigators utklippstavleverktøy på tjeneren når **din** utklippstavle, både for kopiering og
liming, uansett hva terminalen din støtter.

Du trenger:

- **På datamaskinen din**: en X-tjener. Alle X11-skrivebord har en; på Wayland gjør XWayland jobben og deler
  utklippstavlen med Wayland-programmer.
- **På tjeneren**: `xclip` (eller `xsel`) og `xauth` (`sudo apt install xclip xauth`, eller `sudo dnf install xclip
  xorg-x11-xauth`), og `X11Forwarding yes` i `/etc/ssh/sshd_config`, som de fleste distribusjoner allerede setter.
  Sjekk med `sudo sshd -T | grep -i x11forwarding`.

Koble deretter til med **`-Y`**:

```sh
ssh -Y user@server
```

Første gang kan du se `/usr/bin/xauth: file /home/user/.Xauthority does not exist`. Det er harmløst: `xauth` lager
filen, og meldingen kommer ikke tilbake. For å sjekke at det virker:

```sh
echo $DISPLAY                            # something like localhost:10.0
echo hello | xclip -selection clipboard  # then paste on your computer
```

Start Navigator fra den samme økten, med *Bruk systemets utklippstavle* på. For å videresende X11 hver gang du kobler til
den tjeneren, legg dette til i `~/.ssh/config` på datamaskinen din:

```
Host server
    ForwardX11 yes
    ForwardX11Trusted yes
```

Ting du bør vite:

- **Sikkerhet.** `-Y` gir tjeneren tillit til X-økten din: et program på den, eller hvem som helst med root der, kan
  lese tastetrykkene, skjermen og utklippstavlen din mens du er tilkoblet. Bruk det bare med tjenere du stoler på.
  Ren `-X` begrenser tjeneren, men begrensningen kan også hindre `xclip` i å lese utklippstavlen din, så liming
  fungerer kanskje ikke.
- **Liming har en kort forsinkelse.** Hver liming i Navigator starter `xclip` på tjeneren, som henter utklippstavlen din
  over nettverket. Noen hundre millisekunder er vanlig over internett. Terminalens limtast unngår rundturen. Hvis
  hentingen tar lengre enn 2 sekunder, gir Navigator opp og limer inn sin egen siste kopi.
- **En kopi kan forsvinne når du kobler fra.** `xclip` fortsetter å tilby kopiert tekst fra tjeneren, så lim den inn et
  sted på datamaskinen din før du logger ut hvis du trenger den etterpå.

### I tmux eller screen

I **tmux** lar du tmux sende OSC 52-kopieringsforespørslene videre til terminalen din ved å legge dette i
`~/.tmux.conf`:

```
set -g set-clipboard on
```

X11-videresending virker i tmux så lenge tmux-økten ble startet fra en ssh-økt med videresending. En økt som ble laget
tidligere, eller koblet til igjen fra en ny forbindelse, beholder den gamle `DISPLAY`. Kjør `export DISPLAY=...` med den
nye verdien der, eller start Navigator i et nytt tmux-vindu.

Hvis en terminal skriver ut rot når du kopierer, kan du slå av terminalveien ved å starte Navigator med
`NAVKIT_CLIPBOARD=off nav`.

## Feilsøking

**Kopier gjør ingenting, eller teksten kommer ikke fram i andre programmer.**
Det er ikke installert noe utklippstavleverktøy, og terminalen din ignorerer Navigators forespørsel. Installer `xclip`
eller `wl-clipboard` (se [Kom i gang](#kom-i-gang)).

**Lim inn limer inn gammel tekst, ikke det jeg nettopp kopierte i et annet program.**
Navigator kunne ikke lese skrivebordets utklippstavle og brukte sin egen siste kopi. Installer et
utklippstavleverktøy. I Ghostty kan du også sette `clipboard-read = allow`. Inntil da bruker du terminalens limtast
(Ctrl+Shift+V).

**Shift+Ins limer inn noe annet enn Ctrl+V.**
Terminalen din fanget Shift+Ins og limte inn *primærmarkeringen* (den siste teksten du markerte hvor som helst) i stedet
for utklippstavlen. I Ghostty fjerner du bindingen som vist ovenfor. I xfce4-terminal og GNOME Terminal bruker du
Ctrl+V.

**En tast gjør ingenting i det hele tatt.**
Terminalen eller skrivebordet ditt beholder trolig den tasten. Fra en utsjekket Navigator-kildekode kan du se hva som
faktisk kommer fram:

```sh
./venv/bin/python tools/keyprobe.py
```

Trykk tasten. Hvis ingenting skrives ut, beholdt terminalen den. Trykk `q` to ganger for å avslutte. Bruk en av de
andre tastene som er nevnt ovenfor, eller bind din egen (neste avsnitt).

**Over ssh kommer ikke kopiert tekst fram til datamaskinen min.**
Tjeneren har ikke noe skrivebord, og din lokale terminal ignorerer OSC 52. Bruk X11-videresending (`ssh -Y`), eller en
terminal som støtter OSC 52; se [På en ekstern tjener over ssh](#på-en-ekstern-tjener-over-ssh).

**Over ssh tar liming et øyeblikk.**
Med X11-videresending henter hver liming utklippstavlen din over nettverket. Bruk terminalens limtast (Ctrl+Shift+V)
for tekst fra datamaskinen din; den trenger ikke rundturen.

**Det virker i én terminal og ikke i en annen.**
Det er forventet. Sjekk den terminalen under [Merknader om terminaler](#merknader-om-terminaler).

## Endre tastene

Hver tast kan du endre selv i **Alternativer > Konfigurasjon > Tastebindinger**, eller i
`~/.config/navigator/keybindings.ini`. En kommando kan ha flere taster, atskilt med komma:

```ini
clipboard_cut = shift+delete, ctrl+x, ctrl+alt+x
clipboard_copy = ctrl+insert, ctrl+c, ctrl+alt+c
clipboard_paste = shift+insert, ctrl+v, ctrl+alt+v
```

En tast kan høre til bare én kommando på samme sted. For å gi Ctrl+C til noe annet i redigereren må du først ta den bort
fra `clipboard_copy`.

Navigator skriver filen med alle standardverdiene første gang det starter, og beholder det som står der. Hvis filen din
er eldre enn en endring i standardverdiene, beholder den de gamle tastene dine. Velg kommandoen i dialogboksen
Tastebindinger og trykk **Standard** for å ta de nye.
