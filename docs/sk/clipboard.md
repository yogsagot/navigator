# Kopírovanie a vkladanie v Navigatore

Kopírovanie a vkladanie v terminálovom programe nie je také jednoduché, ako sa zdá. Navigator nemá vlastné okno,
a preto nemôže komunikovať so schránkou vašej pracovnej plochy priamo tak, ako to robí grafický editor. K schránke
sa dostane dvoma spôsobmi:

- **Malý nástroj pre schránku** nainštalovaný vo vašom počítači (`xclip` alebo `xsel` na X11, `wl-clipboard` na
  Waylande). Navigator odovzdá text nástroju a ten ho vloží do schránky. Je to spoľahlivý spôsob.
- **Váš terminál.** Navigator môže požiadať terminál, aby text vložil do schránky alebo ho z nej prečítal. Niektoré
  terminály to robia, niektoré sa vás najprv opýtajú a niektoré žiadosť úplne ignorujú.

Okrem toho si terminály ponechávajú niektoré klávesy pre seba, takže kláves, ktorý v jednom terminále kopíruje,
nemusí v inom nikdy dorazí k Navigatoru. Táto príručka vysvetľuje, čo funguje kde a ako všetko nastaviť, aby to
jednoducho fungovalo.

## Rýchly štart

1. **Nainštalujte nástroj pre schránku.** Zistite, aký druh relácie pracovnej plochy používate:

   ```sh
   echo $XDG_SESSION_TYPE
   ```

   Potom nainštalujte príslušný nástroj:

   | Relácia   | Debian, Ubuntu, Mint          | Fedora                         |
   |-----------|-------------------------------|--------------------------------|
   | `x11`     | `sudo apt install xclip`      | `sudo dnf install xclip`       |
   | `wayland` | `sudo apt install wl-clipboard` | `sudo dnf install wl-clipboard` |

   `xsel` funguje rovnako dobre ako `xclip`; stačí vám jeden z nich.

2. **V editore používajte Ctrl+C, Ctrl+X a Ctrl+V.** Fungujú vo všetkých doteraz vyskúšaných termináloch.

3. **Ak používate Ghostty**, pridajte tieto riadky do `~/.config/ghostty/config` (alebo `config.ghostty`) a
   Ghostty znova spustite:

   ```
   keybind = ctrl+insert=unbind
   keybind = shift+insert=unbind
   ```

To je všetko, čo väčšina ľudí potrebuje. Zvyšok príručky sú podrobnosti. Spúšťate Navigator na serveri cez ssh?
Pozrite si [Na vzdialenom serveri cez ssh](#na-vzdialenom-serveri-cez-ssh).

## Klávesy

Klávesy závisia od toho, kde v Navigatore práve ste.

### V editore (F4)

| Akcia                                      | Kláves                              |
|--------------------------------------------|-------------------------------------|
| Kopírovať                                  | **Ctrl+C**, Ctrl+Ins alebo Ctrl+Alt+C |
| Vystrihnúť                                 | **Ctrl+X**, Shift+Del alebo Ctrl+Alt+X |
| Vložiť                                     | **Ctrl+V**, Shift+Ins alebo Ctrl+Alt+V |
| Odstrániť označený blok bez kopírovania    | Ctrl+Del                            |

Všetky štyri sú aj na začiatku ponuky **Editor** (na lište ponúk, kým je aktívny editor).

Kopírovanie a vystrihnutie pôsobia na označený blok. Blok označíte tak, že pri pohybe kurzora držíte Shift, alebo
ho myšou vyberiete ťahaním.

Sady klávesov sú tri, pretože žiadna jediná nefunguje všade:

- **Ctrl+Ins / Shift+Del / Shift+Ins** sú pôvodné klávesy DOS Navigatora. Niektoré terminály si Ctrl+Ins a
  Shift+Ins ponechávajú pre seba (pozrite [Poznámky k terminálom](#poznámky-k-terminálom)).
- **Ctrl+C / Ctrl+X / Ctrl+V** sú klávesy, aké používa každý iný program.
- **Ctrl+Alt+C / Ctrl+Alt+X / Ctrl+Alt+V** sú záložná sada pre prípad, že váš terminál alebo pracovná plocha
  zaberá obe ostatné.

> **Prichádzate z DOS Navigatora?** Jeho editor používal Ctrl+C, Ctrl+X a Ctrl+V na Page Down, kurzor nadol a
> prepínanie vkladania/prepisovania (klávesy WordStar). Navigator ich namiesto toho používa pre schránku. PgDn, Down
> a Ins tieto úlohy plnia naďalej. Ani ostatné klávesy WordStar (Ctrl+K…, Ctrl+Q…, Ctrl+E, Ctrl+S a tak ďalej) nie
> sú predvolene priradené; načítajte `keybindings_wordstar.ini` cez Možnosti > Konfigurácia > Klávesové skratky >
> Načítať, aby ste ich dostali späť, alebo `keybindings_dn151.ini`, aby ste dostali aj Ctrl+C/X/V z DN.

### Vo vstupných riadkoch dialógov a na príkazovom riadku

| Akcia       | Kláves                                                                                              |
|-------------|-----------------------------------------------------------------------------------------------------|
| Kopírovať   | Ctrl+Ins: skopíruje výber, alebo celý riadok, ak nie je nič vybrané. Ctrl+C skopíruje výber.        |
| Vystrihnúť  | Shift+Del                                                                                           |
| Vložiť      | Shift+Ins alebo Ctrl+V                                                                              |

Text v riadku vyberiete tak, že pri pohybe kurzora držíte Shift, alebo ťaháte myšou.

Na príkazovom riadku pod panelmi **Ctrl+E a Ctrl+X prechádzajú históriou príkazov späť a dopredu**, takže Ctrl+X tam
nevystrihuje.

### V konzole (Ctrl+O)

Text vyberiete ťahaním myšou, alebo dvojitým kliknutím na slovo. Potom:

| Akcia      | Kláves                                                                            |
|------------|-----------------------------------------------------------------------------------|
| Kopírovať  | Ctrl+Ins, alebo Ctrl+C, keď nebeží žiadny program                                 |
| Vložiť     | Vlastný kláves terminálu na vkladanie (zvyčajne Ctrl+Shift+V), alebo kliknutie stredným tlačidlom |

Keď v konzole beží program, Ctrl+C ide tomuto programu (zvyčajne ho zastaví), ako by ste čakali. Text, ktorý
vložíte, ide takisto bežiacemu programu.

### Ďalšie spôsoby kopírovania

- **Kalkulačka**: tlačidlo *Kopírovať* (Classic) a *Kalkulačka > Kopírovať* (každá podoba) vložia výsledok do
  schránky.
- **Snímač obrazovky** (Alt+Shift+Ins): oblasť presúvajte a meňte jej veľkosť šípkami a Shift+šípkami, potom
  stlačte Enter, čím sa táto časť obrazovky skopíruje ako text -- alebo oblasť vytiahnite myšou a skopíruje sa po
  uvoľnení tlačidla. Esc alebo kliknutie pravým tlačidlom skončí bez kopírovania.
- **Súčet stĺpca** (Alt+Ins v editore so zapnutými zvislými blokmi): sčíta čísla v označenom stĺpci a súčet vloží
  do schránky.

## Myš a primárny výber

V Linuxe sú v skutočnosti dve schránky:

- **schránka**, ktorú napĺňa Kopírovať a číta Vložiť;
- **primárny výber**, ktorý sa naplní samotným výberom textu a vkladá sa stredným tlačidlom myši.

Navigator sa riadi rovnakou konvenciou. Keď ťaháte myšou cez text v editore, v konzole alebo vo vstupnom riadku,
stane sa primárnym výberom a **kliknutie stredným tlačidlom** vloží primárny výber. **Dvojité kliknutie** vyberie
slovo.

Keďže Navigator používa myš sám, vlastný výber myšou v termináli je mimo dosahu, kým Navigator beží. Ak ho
chcete aj tak použiť (na výber textu spôsobom terminálu alebo na jeho ponuku pravého tlačidla), pri ťahaní alebo
kliknutí **držte Shift**. Vo väčšine terminálov to funguje.

## Vlastné vkladanie terminálu

Váš terminál má vlastný kláves na vkladanie, zvyčajne **Ctrl+Shift+V**, a položku Paste vo svojej ponuke. Toto
vkladanie robí terminál: napíše obsah schránky pracovnej plochy do Navigatora, akoby ste ho napísali vy. Funguje
bez ohľadu na nastavenia Navigatora a bez ohľadu na to, či je nainštalovaný nástroj pre schránku.

Preto môže vkladanie textu skopírovaného v inom programe fungovať bezchybne, zatiaľ čo kopírovanie *z* Navigatora
nie: prvý smer je vecou terminálu, druhý Navigatora.

## Nastavenie „Používať systémovú schránku“

**Možnosti > Konfigurácia > Nastavenie systému > Používať systémovú schránku**

- **Zapnuté** (predvolené): Kopírovať vloží text do schránky vašej pracovnej plochy, aby ho mohli vložiť iné
  programy, a Vložiť číta schránku pracovnej plochy.
- **Vypnuté**: Navigator si vedie vlastnú súkromnú schránku, ako to robil DOS Navigator. Nič, čo skopírujete,
  Navigator neopustí. Vlastné vkladanie terminálu (Ctrl+Shift+V) naďalej prináša to, čo je v schránke pracovnej
  plochy.

Navigator si vždy ponecháva vlastnú kópiu toho, čo ste naposledy skopírovali, nech je toto nastavené akokoľvek.

## Poznámky k terminálom

Niektoré terminály si ponechávajú klávesy pre seba skôr, než ich Navigator vôbec uvidí, a líšia sa tým, či
programu dovolia používať schránku.

| Terminál                                  | Berie pre seba                                | Dovolí Navigatoru schránku       | Čo robiť                                 |
|-------------------------------------------|-----------------------------------------------|----------------------------------|------------------------------------------|
| **Ghostty**                               | Ctrl+Ins, Shift+Ins, Shift+PgUp/PgDn/Home/End | Kopírovanie: áno. Vkladanie: najprv sa opýta | Zrušte priradenie klávesov (nižšie) |
| **xfce4-terminal, GNOME Terminal, Tilix** | Ctrl+Ins, Shift+Ins (nedá sa zmeniť)          | Nie                              | Nainštalujte nástroj pre schránku; používajte Ctrl+C/X/V |
| **PyCharm a ďalšie terminály JetBrains**  | –                                             | Nie                              | Nainštalujte nástroj pre schránku        |

### Ghostty

Ghostty predvolene používa **Ctrl+Ins** na kopírovanie vlastného výberu a **Shift+Ins** na vloženie primárneho
výberu, takže tieto klávesy k Navigatoru nikdy nedorazia. Na posúvanie používa aj Shift+PgUp, Shift+PgDn,
Shift+Home a Shift+End, ktoré editor potrebuje na označovanie textu. Pridajte toto do konfiguračného súboru
Ghostty a Ghostty znova spustite (zatvorte každé okno; nová karta nestačí):

```
keybind = ctrl+insert=unbind
keybind = shift+insert=unbind
keybind = shift+page_up=unbind
keybind = shift+page_down=unbind
keybind = shift+home=unbind
keybind = shift+end=unbind
```

V samotnom Ghostty môžete kopírovať a vkladať naďalej pomocou Ctrl+Shift+C a Ctrl+Shift+V.

Ghostty žiada o povolenie, kým program smie schránku *čítať*. Ak nemáte nainštalovaný nástroj pre schránku,
Navigator na vašu odpoveď nečaká a vloží svoju poslednú kópiu. Ak chcete, aby Navigator mohol schránku čítať bez
pýtania, pridajte:

```
clipboard-read = allow
```

Ak chcete vidieť, ktoré klávesy Ghostty viaže, spustite `ghostty +list-keybinds --default`.

### xfce4-terminal, GNOME Terminal, Tilix

Všetky tieto terminály sú postavené na rovnakej knižnici (VTE), ktorá si **Ctrl+Ins** (kopírovať) a **Shift+Ins**
(vložiť primárny výber) obsluhuje sama. Nastavenie, ktoré by tieto klávesy vrátilo, neexistuje, preto namiesto nich
používajte **Ctrl+C / Ctrl+X / Ctrl+V** (alebo Ctrl+Alt+C / X / V).

Ignorujú aj žiadosti programu o použitie schránky, takže na kopírovanie z Navigatora je **nástroj pre schránku
nevyhnutný**.

V **xfce4-terminal** navyše otvorte *Edit > Preferences > Advanced* a zapnite **Disable all menu access keys** a
**Disable menu shortcut key**. Inak terminál otvára vlastné ponuky na Alt+E, Alt+F, Alt+V, Alt+T, Alt+B, Alt+H a
F10, ktoré používa Navigator. S schránkou to nesúvisí, no je to ďalšia vec, na ktorú by ste narazili.

### PyCharm a ďalšie IDE od JetBrains

Vstavaný terminál ignoruje žiadosti programu o použitie schránky, preto nainštalujte nástroj pre schránku. Pri
vypnutej voľbe *Používať systémovú schránku* funguje kopírovanie a vkladanie vnútri Navigatora aj bez neho.

## Bez nástroja pre schránku

Navigator funguje aj bez nainštalovaného nástroja pre schránku:

- Kopírovanie a vkladanie **vnútri Navigatora** funguje. Keď sa schránka pracovnej plochy nedá prečítať, Navigator
  vloží svoju poslednú kópiu. Prvýkrát, keď sa to stane, správa navrhne nainštalovať nástroj pre schránku.
- Kopírovanie **z Navigatora** do iných programov funguje, len ak terminál žiadosť prijme (Ghostty áno;
  xfce4-terminal, GNOME Terminal a PyCharm nie).
- Vkladanie **do Navigatora** z iných programov funguje vždy pomocou vlastného klávesu terminálu na vkladanie
  (Ctrl+Shift+V).

Háčik je v tom, že Vložiť v Navigatore potom môže vložiť to, čo *ste naposledy skopírovali v Navigatore*, nie to, čo
ste odvtedy skopírovali v inom programe.

## Na vzdialenom serveri cez ssh

Keď spúšťate Navigator na inom počítači cez ssh, Navigator beží *tam*, ale schránka, ktorú chcete, je na *vašom*
počítači. Nástroj pre schránku na serveri sám nepomôže: server nemá pracovnú plochu, takže `xclip` tam nemá kam
text vložiť. Priepasť možno preklenúť tromi spôsobmi a môžete použiť aj viac než jeden.

**Kopírovanie a vkladanie vnútri Navigatora funguje vždy**, nech nastavíte čokoľvek. Keď schránka na vašom počítači
nie je dostupná, Navigator vloží svoju poslednú kópiu.

### Vkladanie dovnútra: kláves terminálu na vkladanie

Vlastné vkladanie vášho terminálu (zvyčajne **Ctrl+Shift+V**, alebo jeho ponuka) napíše obsah vašej lokálnej
schránky do relácie ssh. Nepotrebuje žiadne nastavenie a je to najrýchlejší spôsob, ako priniesť text z vášho
počítača, keďže nič nemusí cestovať späť po schránku. Vlastné klávesy Navigatora na vkladanie sú potrebné len pre
text, ktorý ste skopírovali vnútri Navigatora.

### Kopírovanie von: váš terminál (OSC 52)

Navigator žiada váš lokálny terminál, aby skopírovaný text vložil do vašej schránky, pomocou vlastnosti terminálu
nazývanej OSC 52. Žiadosť putuje spojením ssh ako každý iný výstup, takže na serveri nepotrebuje nič. Či
funguje, závisí od vášho **lokálneho** terminálu:

| Terminál                                  | Kopírovanie von                                  |
|-------------------------------------------|--------------------------------------------------|
| Ghostty, WezTerm, foot                    | Funguje                                          |
| kitty                                     | Funguje (`clipboard_control` musí povoľovať `write-clipboard`, ako predvolene povoľuje) |
| Alacritty                                 | Funguje (`osc52` v `[terminal]` nesmie byť `Disabled`) |
| xfce4-terminal, GNOME Terminal, Tilix     | Nepodporované; použite preposielanie X11 (nižšie) |
| PyCharm a ďalšie terminály JetBrains      | Nepodporované                                    |

Ak chcete svoj terminál vyskúšať bez Navigatora, spustite toto na serveri a potom vložte na svojom počítači:

```sh
printf '\e]52;c;%s\a' "$(printf hello | base64)"
```

Ak `hello` dorazí, funguje aj kopírovanie z Navigatora. Ak nie, váš terminál ignoruje OSC 52.

OSC 52 môže schránku aj *čítať*, ale väčšina terminálov to odmieta alebo sa najprv opýta, preto na vkladanie
dovnútra používajte kláves terminálu na vkladanie.

### Oba smery: preposielanie X11

ssh dokáže prenášať spojenia X11 zo servera späť na váš počítač. Server potom dostane `DISPLAY`, ktorý vedie na
vašu pracovnú plochu, a nástroj Navigatora pre schránku na serveri sa dostane k **vašej** schránke, na kopírovanie
aj vkladanie, bez ohľadu na to, čo váš terminál podporuje.

Potrebujete:

- **Na svojom počítači**: server X. Má ho každá pracovná plocha X11; na Waylande túto úlohu plní XWayland a
  schránku zdieľa s programami Waylandu.
- **Na serveri**: `xclip` (alebo `xsel`) a `xauth` (`sudo apt install xclip xauth`, alebo `sudo dnf install xclip
  xorg-x11-xauth`) a `X11Forwarding yes` v `/etc/ssh/sshd_config`, čo väčšina distribúcií už nastavuje.
  Overíte to pomocou `sudo sshd -T | grep -i x11forwarding`.

Potom sa pripojte s **`-Y`**:

```sh
ssh -Y user@server
```

Prvýkrát sa môže zobraziť `/usr/bin/xauth: file /home/user/.Xauthority does not exist`. To je neškodné: `xauth`
súbor vytvorí a správa sa už nevráti. Ako overiť, že to funguje:

```sh
echo $DISPLAY                            # something like localhost:10.0
echo hello | xclip -selection clipboard  # then paste on your computer
```

Navigator spustite z tej istej relácie so zapnutým *Používať systémovú schránku*. Ak chcete preposielať X11 pri
každom pripojení k tomuto serveru, pridajte toto do `~/.ssh/config` na svojom počítači:

```
Host server
    ForwardX11 yes
    ForwardX11Trusted yes
```

Čo treba vedieť:

- **Bezpečnosť.** `-Y` dôveruje serveru vašu reláciu X: program na ňom alebo ktokoľvek s právami root tam môže
  čítať vaše stlačenia klávesov, obrazovku a schránku, kým ste pripojení. Používajte ho len so servermi, ktorým
  dôverujete. Obyčajné `-X` server obmedzí, ale obmedzenie môže zabrániť aj tomu, aby `xclip` čítal vašu schránku,
  takže vkladanie nemusí fungovať.
- **Vkladanie má krátke oneskorenie.** Každé vloženie v Navigatore spustí na serveri `xclip`, ktorý načíta vašu
  schránku cez sieť. Niekoľko stoviek milisekúnd je cez internet normálne. Kláves terminálu na vkladanie sa tejto
  okľuke vyhne. Ak načítanie trvá dlhšie ako 2 sekundy, Navigator to vzdá a vloží svoju poslednú kópiu.
- **Kópia môže po odpojení zmiznúť.** `xclip` obsluhuje skopírovaný text zo servera, takže ho vložte niekam na
  svojom počítači skôr, než sa odhlásite, ak ho potrebujete aj potom.

### V tmux alebo screen

V **tmux** nechajte tmux posielať žiadosti o kopírovanie OSC 52 ďalej vášmu terminálu tak, že do `~/.tmux.conf`
pridáte:

```
set -g set-clipboard on
```

Preposielanie X11 funguje v tmux, pokiaľ bola relácia tmux spustená z relácie ssh s preposielaním. Skôr vytvorená
relácia alebo relácia pripojená znova z nového spojenia si ponecháva starý `DISPLAY`. Spustite tam `export
DISPLAY=...` s novou hodnotou, alebo spustite Navigator v novom okne tmux.

Ak terminál pri kopírovaní vypisuje nezmysly, cestu cez terminál môžete vypnúť spustením Navigatora s
`NAVKIT_CLIPBOARD=off nav`.

## Riešenie problémov

**Kopírovanie nerobí nič, alebo text nedorazí do iných programov.**
Nie je nainštalovaný nástroj pre schránku a váš terminál ignoruje žiadosť Navigatora. Nainštalujte `xclip` alebo
`wl-clipboard` (pozrite [Rýchly štart](#rýchly-štart)).

**Vkladanie vloží starý text, nie to, čo som práve skopíroval v inom programe.**
Navigator nemohol prečítať schránku pracovnej plochy a použil svoju poslednú kópiu. Nainštalujte nástroj pre
schránku. V Ghostty môžete nastaviť aj `clipboard-read = allow`. Dovtedy používajte kláves terminálu na vkladanie
(Ctrl+Shift+V).

**Shift+Ins vkladá niečo iné než Ctrl+V.**
Váš terminál zachytil Shift+Ins a vložil *primárny výber* (text, ktorý ste naposledy kdekoľvek zvýraznili) namiesto
schránky. V Ghostty zrušte priradenie, ako je uvedené vyššie. V xfce4-terminal a GNOME Terminal používajte Ctrl+V.

**Kláves nerobí vôbec nič.**
Váš terminál alebo pracovná plocha si ten kláves pravdepodobne ponecháva. Zo zdrojového adresára Navigatora si
môžete pozrieť, čo skutočne dorazí:

```sh
./venv/bin/python tools/keyprobe.py
```

Stlačte kláves. Ak sa nevypíše nič, terminál si ho ponechal. Dvojitým stlačením `q` skončíte. Použite iný z vyššie
uvedených klávesov, alebo si priraďte vlastný (nasledujúca časť).

**Cez ssh sa skopírovaný text nikdy nedostane do môjho počítača.**
Server nemá pracovnú plochu a váš lokálny terminál ignoruje OSC 52. Použite preposielanie X11 (`ssh -Y`), alebo
terminál, ktorý OSC 52 podporuje; pozrite [Na vzdialenom serveri cez ssh](#na-vzdialenom-serveri-cez-ssh).

**Cez ssh trvá vkladanie chvíľu.**
Pri preposielaní X11 každé vloženie načítava vašu schránku cez sieť. Pre text z vášho počítača používajte kláves
terminálu na vkladanie (Ctrl+Shift+V); okľuku nepotrebuje.

**V jednom termináli to funguje a v inom nie.**
To je očakávané. Pozrite si ten terminál v časti [Poznámky k terminálom](#poznámky-k-terminálom).

## Zmena klávesov

Každý kláves môžete zmeniť v **Možnosti > Konfigurácia > Klávesové skratky**, alebo v
`~/.config/navigator/keybindings.ini`. Príkaz môže mať viac klávesov oddelených čiarkami:

```ini
clipboard_cut = shift+delete, ctrl+x, ctrl+alt+x
clipboard_copy = ctrl+insert, ctrl+c, ctrl+alt+c
clipboard_paste = shift+insert, ctrl+v, ctrl+alt+v
```

Kláves môže patriť len jednému príkazu na tom istom mieste. Ak chcete v editore dať Ctrl+C niečomu inému, najprv
ho odoberte príkazu `clipboard_copy`.

Navigator súbor pri prvom spustení zapíše so všetkými predvolenými hodnotami a ponecháva to, čo je v ňom zapísané.
Ak je váš súbor starší než zmena predvolených hodnôt, ponechá vaše staré klávesy. Vyberte príkaz v dialógu
Klávesové skratky a stlačením **Predvolené** vezmite nové.
