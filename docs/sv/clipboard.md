# Kopiera och klistra in i Navigator

Att kopiera och klistra in i ett terminalprogram är inte så enkelt som det verkar. Navigator har inget eget fönster
och kan därför inte tala direkt med skrivbordets urklipp, som en grafisk redigerare kan. Det finns två vägar dit:

- **Ett litet urklippsverktyg** installerat på datorn (`xclip` eller `xsel` under X11, `wl-clipboard` under Wayland).
  Navigator lämnar texten till verktyget, och verktyget lägger den i urklipp. Det här är det pålitliga sättet.
- **Terminalen.** Navigator kan be terminalen att lägga text i urklipp eller att läsa tillbaka den. Vissa terminaler
  gör det, vissa frågar dig först och vissa struntar helt i begäran.

Dessutom behåller terminaler vissa tangenter för egen del, så en tangent som kopierar i en terminal kanske aldrig når
Navigator i en annan. Den här guiden förklarar vad som fungerar var, och hur du ställer in allt så att det bara
fungerar.

## Snabbstart

1. **Installera ett urklippsverktyg.** Ta reda på vilken sorts skrivbordssession du kör:

   ```sh
   echo $XDG_SESSION_TYPE
   ```

   Installera sedan verktyget för den:

   | Session   | Debian, Ubuntu, Mint          | Fedora                         |
   |-----------|-------------------------------|--------------------------------|
   | `x11`     | `sudo apt install xclip`      | `sudo dnf install xclip`       |
   | `wayland` | `sudo apt install wl-clipboard` | `sudo dnf install wl-clipboard` |

   `xsel` fungerar lika bra som `xclip`; du behöver bara ett av dem.

2. **Använd Ctrl+C, Ctrl+X och Ctrl+V i redigeraren.** De fungerar i alla terminaler som har provats hittills.

3. **Om du använder Ghostty**, lägg till de här raderna i `~/.config/ghostty/config` (eller `config.ghostty`) och
   starta om Ghostty:

   ```
   keybind = ctrl+insert=unbind
   keybind = shift+insert=unbind
   ```

Det är allt de flesta behöver. Resten av guiden är detaljerna bakom. Kör du Navigator på en server över ssh? Se
[På en fjärrserver över ssh](#på-en-fjärrserver-över-ssh).

## Tangenter

Tangenterna beror på var i Navigator du befinner dig.

### I redigeraren (F4)

| För att                                    | Tryck på                            |
|--------------------------------------------|-------------------------------------|
| Kopiera                                    | **Ctrl+C**, Ctrl+Ins eller Ctrl+Alt+C |
| Klippa ut                                  | **Ctrl+X**, Shift+Del eller Ctrl+Alt+X |
| Klistra in                                 | **Ctrl+V**, Shift+Ins eller Ctrl+Alt+V |
| Ta bort det markerade blocket utan att kopiera det | Ctrl+Del                    |

Alla fyra finns också överst i menyn **Editor** (på menyraden medan en redigerare är aktiv).

Kopiera och Klipp ut verkar på det markerade blocket. Markera ett block genom att hålla ned Shift medan du flyttar
markören, eller genom att dra med musen.

Det finns tre uppsättningar tangenter eftersom ingen enskild uppsättning fungerar överallt:

- **Ctrl+Ins / Shift+Del / Shift+Ins** är de ursprungliga tangenterna från DOS Navigator. Vissa terminaler behåller
  Ctrl+Ins och Shift+Ins för egen del (se [Om olika terminaler](#om-olika-terminaler)).
- **Ctrl+C / Ctrl+X / Ctrl+V** är de tangenter som alla andra program använder.
- **Ctrl+Alt+C / Ctrl+Alt+X / Ctrl+Alt+V** är en reservuppsättning, ifall terminalen eller skrivbordet tar de två
  andra.

> **Kommer du från DOS Navigator?** Dess redigerare använde Ctrl+C, Ctrl+X och Ctrl+V för Page Down, markören nedåt
> och växling mellan infogning och överskrivning (WordStar-tangenter). Navigator använder dem för urklipp i stället.
> PgDn, Down och Ins gör fortfarande de sakerna. De andra WordStar-tangenterna (Ctrl+K…, Ctrl+Q…, Ctrl+E, Ctrl+S och
> så vidare) är inte heller bundna som standard; läs in `keybindings_wordstar.ini` från *Alternativ > Konfiguration >
> Tangentbindningar > Läs in* för att få tillbaka dem, eller `keybindings_dn151.ini` för att också få DN:s Ctrl+C/X/V.

### I dialogrutornas inmatningsrader och på kommandoraden

| För att    | Tryck på                                                                                             |
|------------|------------------------------------------------------------------------------------------------------|
| Kopiera    | Ctrl+Ins: kopierar markeringen, eller hela raden om inget är markerat. Ctrl+C kopierar en markering. |
| Klippa ut  | Shift+Del                                                                                            |
| Klistra in | Shift+Ins eller Ctrl+V                                                                               |

Markera text på en rad genom att hålla ned Shift och flytta markören, eller genom att dra med musen.

På kommandoraden under panelerna **går Ctrl+E och Ctrl+X bakåt och framåt i kommandohistoriken**, så Ctrl+X klipper
inte ut där.

### I konsolen (Ctrl+O)

Markera text genom att dra med musen, eller dubbelklicka på ett ord. Sedan:

| För att    | Tryck på                                                                       |
|------------|--------------------------------------------------------------------------------|
| Kopiera    | Ctrl+Ins, eller Ctrl+C när inget program körs                                  |
| Klistra in | Terminalens egen tangent för att klistra in (oftast Ctrl+Shift+V), eller ett mittenklick |

När ett program körs i konsolen går Ctrl+C till det programmet (oftast för att stoppa det), som man kan vänta sig.
Text som du klistrar in går också till programmet som körs.

### Andra sätt att kopiera

- **Kalkylator**: knappen *Kopiera* (Classic) och *Kalkylator > Kopiera* (alla varianter) lägger resultatet i
  urklipp.
- **Skärmklipp** (Alt+Shift+Ins): flytta området och ändra dess storlek med pilarna och Shift+pilarna, och tryck
  sedan på Enter för att kopiera den delen av skärmen som text -- eller dra ut området med musen, så kopieras det när
  du släpper. Esc eller ett högerklick avslutar utan att kopiera.
- **Kolumnsumma** (Alt+Ins i redigeraren, med vertikala block påslagna): summerar talen i den markerade kolumnen och
  lägger summan i urklipp.

## Musen och den primära markeringen

I Linux finns det egentligen två urklipp:

- **urklipp**, som fylls av Kopiera och läses av Klistra in;
- den **primära markeringen**, som fylls bara genom att text markeras och klistras in med musens mittenknapp.

Navigator följer samma konvention. När du drar över text i redigeraren, konsolen eller en inmatningsrad blir den
den primära markeringen, och ett **mittenklick** klistrar in den primära markeringen. Ett **dubbelklick** markerar
ett ord.

Eftersom Navigator själv använder musen kan du inte nå terminalens egen musmarkering medan Navigator körs. Vill du
ändå använda den (för att markera text på terminalens sätt, eller nå dess högerklicksmeny), **håll ned Shift**
medan du drar eller klickar. Det fungerar i de flesta terminaler.

## Terminalens egen inklistring

Terminalen har en egen tangent för att klistra in, oftast **Ctrl+Shift+V**, och ett alternativ för att klistra in i
sin meny. Den inklistringen görs av terminalen: den skriver in skrivbordets urklipp i Navigator som om du hade skrivit
det själv. Den fungerar oavsett Navigators inställningar och oavsett om ett urklippsverktyg är installerat.

Det är därför det kan gå bra att klistra in text som kopierats i ett annat program, medan det inte går att kopiera
*ut ur* Navigator: den första riktningen är terminalens uppgift, den andra är Navigators.

## Inställningen ”Använd systemets urklipp”

**Alternativ > Konfiguration > Systeminställningar > Använd systemets urklipp**

- **På** (standard): Kopiera lägger text i skrivbordets urklipp, så att andra program kan klistra in den, och
  Klistra in läser skrivbordets urklipp.
- **Av**: Navigator har ett eget privat urklipp, som DOS Navigator hade. Inget du kopierar lämnar Navigator.
  Terminalens egen inklistring (Ctrl+Shift+V) hämtar fortfarande in det som finns i skrivbordets urklipp.

Navigator behåller alltid en egen kopia av det senaste du kopierade, hur detta än är inställt.

## Om olika terminaler

Vissa terminaler behåller tangenter för egen del innan Navigator ens ser dem, och de skiljer sig åt i om de låter ett
program använda urklipp.

| Terminal                                  | Tar för egen del                              | Låter Navigator använda urklipp | Vad du gör                               |
|-------------------------------------------|-----------------------------------------------|----------------------------------|------------------------------------------|
| **Ghostty**                               | Ctrl+Ins, Shift+Ins, Shift+PgUp/PgDn/Home/End | Kopiera: ja. Klistra in: frågar dig först | Ta bort bindningarna (nedan)    |
| **xfce4-terminal, GNOME Terminal, Tilix** | Ctrl+Ins, Shift+Ins (kan inte ändras)         | Nej                              | Installera ett urklippsverktyg; använd Ctrl+C/X/V |
| **PyCharm och andra JetBrains-terminaler** | –                                            | Nej                              | Installera ett urklippsverktyg           |

### Ghostty

Som standard använder Ghostty **Ctrl+Ins** för att kopiera sin egen markering och **Shift+Ins** för att klistra in
den primära markeringen, så de tangenterna når aldrig Navigator. Ghostty använder också Shift+PgUp, Shift+PgDn,
Shift+Home och Shift+End för att rulla, vilket redigeraren behöver för att markera text. Lägg till detta i Ghosttys
konfigurationsfil och starta om Ghostty (stäng alla fönster; en ny flik räcker inte):

```
keybind = ctrl+insert=unbind
keybind = shift+insert=unbind
keybind = shift+page_up=unbind
keybind = shift+page_down=unbind
keybind = shift+home=unbind
keybind = shift+end=unbind
```

Du kan fortfarande kopiera och klistra in i själva Ghostty med Ctrl+Shift+C och Ctrl+Shift+V.

Ghostty ber om lov innan ett program får *läsa* urklipp. Om du inte har något urklippsverktyg installerat väntar
Navigator inte på ditt svar utan klistrar in sin egen senaste kopia i stället. För att låta Navigator läsa urklipp
utan att fråga, lägg till:

```
clipboard-read = allow
```

Kör `ghostty +list-keybinds --default` för att se vilka tangenter Ghostty binder.

### xfce4-terminal, GNOME Terminal, Tilix

De här terminalerna bygger alla på samma bibliotek (VTE), som själv hanterar **Ctrl+Ins** (kopiera) och
**Shift+Ins** (klistra in den primära markeringen). Det finns ingen inställning som ger tillbaka de tangenterna, så
använd **Ctrl+C / Ctrl+X / Ctrl+V** (eller Ctrl+Alt+C / X / V) i stället.

De struntar också i ett programs begäran om att använda urklipp, så **ett urklippsverktyg krävs** för att kopiera ut
ur Navigator.

I **xfce4-terminal** ska du också öppna *Edit > Preferences > Advanced* och slå på **Disable all menu access keys**
och **Disable menu shortcut key**. Annars öppnar terminalen sina egna menyer på Alt+E, Alt+F, Alt+V, Alt+T, Alt+B,
Alt+H och F10, som Navigator använder. Det har inget med urklipp att göra, men det är nästa sak du skulle stöta på.

### PyCharm och andra JetBrains-IDE:er

Den inbyggda terminalen struntar i ett programs begäran om att använda urklipp, så installera ett urklippsverktyg.
Med *Använd systemets urklipp* avslaget fungerar kopiering och inklistring inuti Navigator utan något.

## Utan urklippsverktyg

Navigator fungerar även utan ett installerat urklippsverktyg:

- Kopiera och klistra in **inuti Navigator** fungerar. När skrivbordets urklipp inte kan läsas klistrar Navigator in
  sin egen senaste kopia. Första gången det händer föreslår ett meddelande att du installerar ett urklippsverktyg.
- Att kopiera **ut ur Navigator** till andra program fungerar bara om terminalen godtar begäran (Ghostty gör det;
  xfce4-terminal, GNOME Terminal och PyCharm gör det inte).
- Att klistra in **i Navigator** från andra program fungerar alltid med terminalens egen tangent för att klistra in
  (Ctrl+Shift+V).

Haken är att Navigators Klistra in då kan klistra in det *du senast kopierade i Navigator*, inte det du sedan dess har
kopierat i ett annat program.

## På en fjärrserver över ssh

När du kör Navigator på en annan dator över ssh körs Navigator *där*, men det urklipp du vill nå finns på *din*
dator. Ett urklippsverktyg på servern kan inte hjälpa på egen hand: servern har inget skrivbord, så `xclip` där har
ingenstans att lägga texten. Det finns tre sätt att överbrygga klyftan, och du kan använda flera av dem.

**Att kopiera och klistra in inuti Navigator fungerar alltid**, vad du än ställer in. När urklipp på din dator inte
kan nås klistrar Navigator in sin egen senaste kopia.

### Klistra in: terminalens tangent för att klistra in

Terminalens egen inklistring (oftast **Ctrl+Shift+V**, eller dess meny) skriver in ditt lokala urklipp i
ssh-sessionen. Den kräver ingen inställning och är det snabbaste sättet att hämta in text från din dator, eftersom
inget behöver gå tillbaka för att hämta den. Navigators egna tangenter för att klistra in behövs bara för text som
du kopierat inuti Navigator.

### Kopiera ut: terminalen (OSC 52)

Navigator ber din lokala terminal att lägga kopierad text i urklipp, med en terminalfunktion som kallas OSC 52.
Begäran går ned genom ssh-anslutningen som all annan utdata, så den kräver inget på servern. Om det fungerar beror på
din **lokala** terminal:

| Terminal                                  | Kopiera ut                                       |
|-------------------------------------------|--------------------------------------------------|
| Ghostty, WezTerm, foot                    | Fungerar                                         |
| kitty                                     | Fungerar (`clipboard_control` måste tillåta `write-clipboard`, vilket det gör som standard) |
| Alacritty                                 | Fungerar (`osc52` i `[terminal]` får inte vara `Disabled`) |
| xfce4-terminal, GNOME Terminal, Tilix     | Stöds inte; använd X11-vidarebefordran (nedan)   |
| PyCharm och andra JetBrains-terminaler    | Stöds inte                                       |

För att prova terminalen utan Navigator, kör detta på servern och klistra sedan in på din dator:

```sh
printf '\e]52;c;%s\a' "$(printf hello | base64)"
```

Om `hello` kommer fram fungerar kopiering ut ur Navigator också. Om inte, struntar terminalen i OSC 52.

OSC 52 kan också *läsa* urklipp, men de flesta terminaler vägrar eller frågar dig först, så använd terminalens
tangent för att klistra in när du hämtar in text.

### Åt båda hållen: X11-vidarebefordran

ssh kan föra X11-anslutningar från servern tillbaka till din dator. Servern får då en `DISPLAY` som leder till ditt
skrivbord, och Navigators urklippsverktyg på servern når **ditt** urklipp, både för att kopiera och för att klistra
in, oavsett vad terminalen stöder.

Du behöver:

- **På din dator**: en X-server. Varje X11-skrivbord har en; under Wayland gör XWayland jobbet och delar urklipp med
  Wayland-program.
- **På servern**: `xclip` (eller `xsel`) och `xauth` (`sudo apt install xclip xauth`, eller `sudo dnf install xclip
  xorg-x11-xauth`), och `X11Forwarding yes` i `/etc/ssh/sshd_config`, vilket de flesta distributioner redan har
  ställt in. Kontrollera med `sudo sshd -T | grep -i x11forwarding`.

Anslut sedan med **`-Y`**:

```sh
ssh -Y user@server
```

Första gången kan du se `/usr/bin/xauth: file /home/user/.Xauthority does not exist`. Det är ofarligt: `xauth`
skapar filen och meddelandet kommer inte tillbaka. För att kontrollera att det fungerar:

```sh
echo $DISPLAY                            # something like localhost:10.0
echo hello | xclip -selection clipboard  # then paste on your computer
```

Starta Navigator från samma session, med *Använd systemets urklipp* påslaget. För att vidarebefordra X11 varje gång
du ansluter till den servern, lägg till detta i `~/.ssh/config` på din dator:

```
Host server
    ForwardX11 yes
    ForwardX11Trusted yes
```

Bra att veta:

- **Säkerhet.** `-Y` anförtror servern din X-session: ett program på den, eller vem som helst med root där, kan läsa
  dina tangenttryckningar, din skärm och ditt urklipp medan du är ansluten. Använd det bara med servrar du litar på.
  Vanliga `-X` begränsar servern, men begränsningen kan också hindra `xclip` från att läsa ditt urklipp, så
  inklistring kanske inte fungerar.
- **Inklistring tar en kort stund.** Varje inklistring i Navigator startar `xclip` på servern, som hämtar ditt
  urklipp över nätverket. Några hundra millisekunder är normalt över internet. Terminalens tangent för att klistra in
  slipper resan fram och tillbaka. Om hämtningen tar längre tid än 2 sekunder ger Navigator upp och klistrar in sin
  egen senaste kopia.
- **En kopia kan försvinna när du kopplar från.** `xclip` fortsätter att leverera kopierad text från servern, så
  klistra in den någonstans på din dator innan du loggar ut om du behöver den efteråt.

### I tmux eller screen

I **tmux** låter du tmux skicka vidare OSC 52-begäranden om kopiering till terminalen genom att lägga till detta i
`~/.tmux.conf`:

```
set -g set-clipboard on
```

X11-vidarebefordran fungerar i tmux så länge tmux-sessionen startades från en ssh-session med vidarebefordran. En
session som skapades tidigare, eller som återansluts från en ny anslutning, behåller den gamla `DISPLAY`. Kör
`export DISPLAY=...` med det nya värdet där, eller starta Navigator i ett nytt tmux-fönster.

Om en terminal skriver ut skräp när du kopierar kan du stänga av vägen genom terminalen genom att starta Navigator
med `NAVKIT_CLIPBOARD=off nav`.

## Felsökning

**Kopiera gör ingenting, eller texten kommer inte fram i andra program.**
Inget urklippsverktyg är installerat, och terminalen struntar i Navigators begäran. Installera `xclip` eller
`wl-clipboard` (se [Snabbstart](#snabbstart)).

**Klistra in klistrar in gammal text, inte det jag just kopierade i ett annat program.**
Navigator kunde inte läsa skrivbordets urklipp och använde sin egen senaste kopia. Installera ett urklippsverktyg. I
Ghostty kan du också ställa in `clipboard-read = allow`. Till dess kan du använda terminalens tangent för att klistra
in (Ctrl+Shift+V).

**Shift+Ins klistrar in något annat än Ctrl+V.**
Terminalen fångade Shift+Ins och klistrade in den *primära markeringen* (den text du senast markerade någonstans) i
stället för urklipp. I Ghostty tar du bort bindningen som visas ovan. I xfce4-terminal och GNOME Terminal använder du
Ctrl+V.

**En tangent gör ingenting alls.**
Terminalen eller skrivbordet behåller troligen den tangenten. Från en utcheckning av Navigators källkod kan du se vad
som faktiskt kommer fram:

```sh
./venv/bin/python tools/keyprobe.py
```

Tryck på tangenten. Om inget skrivs ut behöll terminalen den. Tryck på `q` två gånger för att avsluta. Använd en
annan av tangenterna ovan, eller bind en egen (nästa avsnitt).

**Över ssh når kopierad text aldrig min dator.**
Servern har inget skrivbord, och din lokala terminal struntar i OSC 52. Använd X11-vidarebefordran (`ssh -Y`), eller
en terminal som stöder OSC 52; se [På en fjärrserver över ssh](#på-en-fjärrserver-över-ssh).

**Över ssh tar inklistring en stund.**
Med X11-vidarebefordran hämtar varje inklistring ditt urklipp över nätverket. Använd terminalens tangent för att
klistra in (Ctrl+Shift+V) för text från din dator; den behöver inte resan fram och tillbaka.

**Det fungerar i en terminal men inte i en annan.**
Det är väntat. Slå upp den terminalen i [Om olika terminaler](#om-olika-terminaler).

## Ändra tangenterna

Varje tangent kan du ändra i **Alternativ > Konfiguration > Tangentbindningar**, eller i
`~/.config/navigator/keybindings.ini`. Ett kommando kan ha flera tangenter, åtskilda med kommatecken:

```ini
clipboard_cut = shift+delete, ctrl+x, ctrl+alt+x
clipboard_copy = ctrl+insert, ctrl+c, ctrl+alt+c
clipboard_paste = shift+insert, ctrl+v, ctrl+alt+v
```

En tangent kan bara höra till ett kommando på samma ställe. För att ge Ctrl+C till något annat i redigeraren måste du
först ta bort den från `clipboard_copy`.

Navigator skriver filen med alla sina standardvärden när det startar första gången, och behåller det som står där. Om
din fil är äldre än en ändring av standardvärdena behåller den dina gamla tangenter. Välj kommandot i dialogrutan
*Tangentbindningar* och tryck på **Standard** för att ta de nya.
