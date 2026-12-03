# Kopírování a vkládání v Navigatoru

Kopírování a vkládání v terminálovém programu není tak jednoduché, jak se zdá. Navigator nemá vlastní okno, a proto
nemůže komunikovat se schránkou vašeho pracovního prostředí přímo, jako to dokáže grafický editor. Ke schránce se
dostane dvěma cestami:

- **Malý nástroj pro schránku** nainstalovaný ve vašem počítači (`xclip` nebo `xsel` v X11, `wl-clipboard`
  ve Waylandu). Navigator předá text nástroji a ten jej vloží do schránky. To je spolehlivá cesta.
- **Váš terminál.** Navigator může terminál požádat, aby text vložil do schránky nebo jej z ní přečetl. Některé
  terminály to udělají, jiné se vás nejprve zeptají a některé požadavek zcela ignorují.

Kromě toho si terminály některé klávesy ponechávají pro sebe, takže klávesa, která v jednom terminálu kopíruje,
nemusí v jiném k Navigatoru vůbec dorazit. Tento návod vysvětluje, co kde funguje a jak vše nastavit, aby všechno
prostě fungovalo.

## Rychlý start

1. **Nainstalujte nástroj pro schránku.** Zjistěte, jaký druh relace pracovního prostředí používáte:

   ```sh
   echo $XDG_SESSION_TYPE
   ```

   Pak pro ni nainstalujte nástroj:

   | Relace    | Debian, Ubuntu, Mint          | Fedora                         |
   |-----------|-------------------------------|--------------------------------|
   | `x11`     | `sudo apt install xclip`      | `sudo dnf install xclip`       |
   | `wayland` | `sudo apt install wl-clipboard` | `sudo dnf install wl-clipboard` |

   `xsel` funguje stejně dobře jako `xclip`; stačí vám jeden z nich.

2. **V editoru používejte Ctrl+C, Ctrl+X a Ctrl+V.** Fungují ve všech dosud vyzkoušených terminálech.

3. **Pokud používáte Ghostty**, přidejte tyto řádky do `~/.config/ghostty/config` (nebo `config.ghostty`)
   a Ghostty restartujte:

   ```
   keybind = ctrl+insert=unbind
   keybind = shift+insert=unbind
   ```

To je vše, co většina uživatelů potřebuje. Zbytek návodu popisuje podrobnosti, které za tím stojí. Spouštíte
Navigator na serveru přes ssh? Viz [Na vzdáleném serveru přes ssh](#na-vzdáleném-serveru-přes-ssh).

## Klávesy

Klávesy závisejí na tom, kde v Navigatoru právě jste.

### V editoru (F4)

| Akce                                          | Stiskněte                           |
|-----------------------------------------------|-------------------------------------|
| Kopírovat                                     | **Ctrl+C**, Ctrl+Ins nebo Ctrl+Alt+C |
| Vyjmout                                       | **Ctrl+X**, Shift+Del nebo Ctrl+Alt+X |
| Vložit                                        | **Ctrl+V**, Shift+Ins nebo Ctrl+Alt+V |
| Smazat označený blok bez jeho zkopírování     | Ctrl+Del                            |

Všechny čtyři jsou také na začátku nabídky **Editor** (na liště nabídek, dokud je aktivní editor).

Kopírování a vyjmutí pracují s označeným blokem. Blok označíte tak, že při pohybu kurzoru držíte Shift, nebo
tažením myší.

Sady kláves jsou tři, protože žádná jediná sada nefunguje všude:

- **Ctrl+Ins / Shift+Del / Shift+Ins** jsou původní klávesy DOS Navigatoru. Některé terminály si Ctrl+Ins
  a Shift+Ins ponechávají pro sebe (viz [Poznámky k terminálům](#poznámky-k-terminálům)).
- **Ctrl+C / Ctrl+X / Ctrl+V** jsou klávesy, které používají všechny ostatní programy.
- **Ctrl+Alt+C / Ctrl+Alt+X / Ctrl+Alt+V** jsou záložní sada pro případ, že váš terminál nebo pracovní prostředí
  zabere ty dvě ostatní.

> **Přicházíte z DOS Navigatoru?** Jeho editor používal Ctrl+C, Ctrl+X a Ctrl+V pro posun o stránku dolů, posun
> kurzoru dolů a přepínání vkládání/přepisování (klávesy WordStaru). Navigator je místo toho používá pro schránku.
> PgDn, Down a Ins tyto úkoly plní dál. Ani ostatní klávesy WordStaru (Ctrl+K…, Ctrl+Q…, Ctrl+E, Ctrl+S a tak dále)
> nejsou ve výchozím stavu přiřazeny; načtěte `keybindings_wordstar.ini` přes *Volby > Konfigurace > Klávesové
> zkratky > Načíst*, abyste je získali zpět, nebo `keybindings_dn151.ini`, abyste získali i Ctrl+C/X/V z DN.

### Ve vstupních řádcích dialogových oken a na příkazovém řádku

| Akce      | Stiskněte                                                                                              |
|-----------|--------------------------------------------------------------------------------------------------------|
| Kopírovat | Ctrl+Ins: zkopíruje výběr, nebo celý řádek, pokud není nic vybráno. Ctrl+C zkopíruje výběr.            |
| Vyjmout   | Shift+Del                                                                                              |
| Vložit    | Shift+Ins nebo Ctrl+V                                                                                  |

Text v řádku vyberete tak, že držíte Shift a pohybujete kurzorem, nebo tažením myší.

Na příkazovém řádku pod panely **Ctrl+E a Ctrl+X procházejí historií příkazů dozadu a dopředu**, takže Ctrl+X tam
nevyjímá.

### V konzoli (Ctrl+O)

Text vyberte tažením myší nebo poklepáním na slovo. Potom:

| Akce      | Stiskněte                                                                   |
|-----------|-----------------------------------------------------------------------------|
| Kopírovat | Ctrl+Ins, nebo Ctrl+C, když neběží žádný program                            |
| Vložit    | Vlastní klávesa terminálu pro vložení (obvykle Ctrl+Shift+V), nebo prostřední tlačítko myši |

Když v konzoli běží program, Ctrl+C jde tomuto programu (obvykle jej zastaví), jak byste čekali. Text, který
vložíte, jde také běžícímu programu.

### Další způsoby kopírování

- **Kalkulačka**: tlačítko *Kopírovat* (Classic) a *Kalkulačka > Kopírovat* (ve všech podobách) vloží výsledek do
  schránky.
- **Snímání obrazovky** (Alt+Shift+Ins): oblast posouvejte a měňte její velikost šipkami a Shift+šipkami, potom
  stiskněte Enter a tato část obrazovky se zkopíruje jako text -- nebo oblast vytáhněte myší a zkopíruje se, jakmile
  tlačítko pustíte. Esc nebo pravé tlačítko myši odejde bez kopírování.
- **Součet sloupce** (Alt+Ins v editoru se zapnutými svislými bloky): sečte čísla v označeném sloupci a vloží součet
  do schránky.

## Myš a primární výběr

V Linuxu jsou ve skutečnosti dvě schránky:

- **schránka**, kterou plní Kopírovat a čte Vložit;
- **primární výběr**, který se plní pouhým výběrem textu a vkládá se prostředním tlačítkem myši.

Navigator se drží stejné konvence. Když táhnete myší přes text v editoru, v konzoli nebo ve vstupním řádku, stane se
primárním výběrem, a **kliknutí prostředním tlačítkem** vloží primární výběr. **Poklepání** vybere slovo.

Protože Navigator myš používá sám, vlastní výběr myší vašeho terminálu není během běhu Navigatoru dostupný. Chcete-li
jej přesto použít (vybrat text způsobem terminálu nebo otevřít jeho kontextovou nabídku), **držte Shift** při tažení
nebo klikání. To funguje ve většině terminálů.

## Vlastní vkládání terminálu

Váš terminál má vlastní klávesu pro vložení, obvykle **Ctrl+Shift+V**, a položku Paste ve své nabídce. Toto vložení
provádí terminál: napíše obsah schránky pracovního prostředí do Navigatoru, jako byste jej psali vy. Funguje bez
ohledu na nastavení Navigatoru a na to, zda je nainstalován nástroj pro schránku.

Proto může vkládání textu zkopírovaného v jiném programu fungovat bez problémů, zatímco kopírování *z* Navigatoru
ne: první směr je úkolem terminálu, druhý úkolem Navigatoru.

## Nastavení „Systémová schránka“

**Volby > Konfigurace > Systém > Systémová schránka**

- **Zapnuto** (výchozí): Kopírovat vloží text do schránky vašeho pracovního prostředí, takže jej mohou vložit jiné
  programy, a Vložit čte schránku pracovního prostředí.
- **Vypnuto**: Navigator si vede vlastní soukromou schránku, jako to dělal DOS Navigator. Nic z toho, co
  zkopírujete, Navigator neopustí. Vlastní vložení terminálu (Ctrl+Shift+V) stále přinese cokoli, co obsahuje
  schránka pracovního prostředí.

Navigator si vždy uchovává vlastní kopii naposledy zkopírovaného textu, ať je toto nastavení jakékoli.

## Poznámky k terminálům

Některé terminály si ponechávají klávesy pro sebe dříve, než je Navigator vůbec uvidí, a liší se v tom, zda dovolí
programu používat schránku.

| Terminál                                  | Ponechává si                                  | Dovolí Navigatoru používat schránku | Co dělat                                  |
|-------------------------------------------|-----------------------------------------------|-------------------------------------|-------------------------------------------|
| **Ghostty**                               | Ctrl+Ins, Shift+Ins, Shift+PgUp/PgDn/Home/End | Kopírování: ano. Vkládání: nejprve se zeptá | Zrušte přiřazení kláves (níže)     |
| **xfce4-terminal, GNOME Terminal, Tilix** | Ctrl+Ins, Shift+Ins (nelze změnit)            | Ne                                  | Nainstalujte nástroj pro schránku; používejte Ctrl+C/X/V |
| **PyCharm a jiné terminály JetBrains**    | –                                             | Ne                                  | Nainstalujte nástroj pro schránku         |

### Ghostty

Ve výchozím stavu Ghostty používá **Ctrl+Ins** ke kopírování vlastního výběru a **Shift+Ins** k vložení primárního
výběru, takže tyto klávesy k Navigatoru nikdy nedorazí. Shift+PgUp, Shift+PgDn, Shift+Home a Shift+End používá také
k posouvání, a ty editor potřebuje k označování textu. Přidejte toto do konfiguračního souboru Ghostty a Ghostty
restartujte (zavřete všechna okna; nová karta nestačí):

```
keybind = ctrl+insert=unbind
keybind = shift+insert=unbind
keybind = shift+page_up=unbind
keybind = shift+page_down=unbind
keybind = shift+home=unbind
keybind = shift+end=unbind
```

V samotném Ghostty můžete dál kopírovat a vkládat pomocí Ctrl+Shift+C a Ctrl+Shift+V.

Ghostty žádá o svolení, než smí program schránku *číst*. Pokud nemáte nainstalovaný nástroj pro schránku, Navigator
na vaši odpověď nečeká a místo toho vloží svou vlastní poslední kopii. Chcete-li Navigatoru dovolit číst schránku
bez ptaní, přidejte:

```
clipboard-read = allow
```

Které klávesy Ghostty přiřazuje, zjistíte příkazem `ghostty +list-keybinds --default`.

### xfce4-terminal, GNOME Terminal, Tilix

Tyto terminály jsou všechny postaveny na stejné knihovně (VTE), která sama obsluhuje **Ctrl+Ins** (kopírování)
a **Shift+Ins** (vložení primárního výběru). Žádné nastavení, které by tyto klávesy vrátilo, neexistuje, proto
místo nich používejte **Ctrl+C / Ctrl+X / Ctrl+V** (nebo Ctrl+Alt+C / X / V).

Navíc ignorují požadavky programu na použití schránky, takže pro kopírování z Navigatoru **je nástroj pro schránku
nezbytný**.

V **xfce4-terminal** také otevřete *Edit > Preferences > Advanced* a zapněte **Disable all menu access keys**
a **Disable menu shortcut key**. Jinak terminál otevírá své vlastní nabídky na Alt+E, Alt+F, Alt+V, Alt+T, Alt+B,
Alt+H a F10, které Navigator používá. Se schránkou to nesouvisí, ale je to další věc, na kterou byste narazili.

### PyCharm a jiná IDE JetBrains

Vestavěný terminál ignoruje požadavky programu na použití schránky, proto nainstalujte nástroj pro schránku. Při
vypnuté volbě *Systémová schránka* funguje kopírování a vkládání uvnitř Navigatoru i bez něj.

## Bez nástroje pro schránku

Navigator funguje i bez nainstalovaného nástroje pro schránku:

- Kopírování a vkládání **uvnitř Navigatoru** funguje. Když schránku pracovního prostředí nelze přečíst, Navigator
  vloží svou vlastní poslední kopii. Když se to stane poprvé, zpráva doporučí nainstalovat nástroj pro schránku.
- Kopírování **z Navigatoru** do jiných programů funguje jen tehdy, když váš terminál požadavek přijme (Ghostty ano;
  xfce4-terminal, GNOME Terminal a PyCharm ne).
- Vkládání **do Navigatoru** z jiných programů funguje vždy pomocí vlastní klávesy terminálu pro vložení
  (Ctrl+Shift+V).

Háček je v tom, že Vložit v Navigatoru pak může vložit to, co *jste naposledy zkopírovali v Navigatoru*, a ne to,
co jste mezitím zkopírovali v jiném programu.

## Na vzdáleném serveru přes ssh

Když Navigator spouštíte na jiném počítači přes ssh, Navigator běží *tam*, ale schránka, kterou chcete, je na *vašem*
počítači. Nástroj pro schránku na serveru sám nepomůže: server nemá pracovní prostředí, takže `xclip` tam nemá kam
text vložit. Tuto mezeru lze překlenout třemi způsoby a můžete jich použít i více.

**Kopírování a vkládání uvnitř Navigatoru funguje vždy**, ať nastavíte cokoli. Když schránka na vašem počítači není
dosažitelná, Navigator vloží svou vlastní poslední kopii.

### Vkládání dovnitř: klávesa terminálu pro vložení

Vlastní vložení vašeho terminálu (obvykle **Ctrl+Shift+V** nebo jeho nabídka) napíše vaši místní schránku do relace
ssh. Nepotřebuje žádné nastavení a je to nejrychlejší způsob, jak přenést text z vašeho počítače, protože nic nemusí
cestovat zpět, aby se text načetl. Vlastní klávesy Navigatoru pro vložení potřebujete jen pro text, který jste
zkopírovali uvnitř Navigatoru.

### Kopírování ven: váš terminál (OSC 52)

Navigator žádá váš místní terminál, aby zkopírovaný text vložil do vaší schránky, pomocí funkce terminálu zvané
OSC 52. Požadavek putuje spojením ssh jako jakýkoli jiný výstup, takže na serveru nic nepotřebuje. Zda funguje,
závisí na vašem **místním** terminálu:

| Terminál                                  | Kopírování ven                                   |
|-------------------------------------------|--------------------------------------------------|
| Ghostty, WezTerm, foot                    | Funguje                                          |
| kitty                                     | Funguje (`clipboard_control` musí povolovat `write-clipboard`, což ve výchozím stavu dělá) |
| Alacritty                                 | Funguje (`osc52` v `[terminal]` nesmí být `Disabled`) |
| xfce4-terminal, GNOME Terminal, Tilix     | Nepodporováno; použijte přesměrování X11 (níže)  |
| PyCharm a jiné terminály JetBrains        | Nepodporováno                                    |

Chcete-li svůj terminál vyzkoušet bez Navigatoru, spusťte na serveru tento příkaz a pak vložte text na svém
počítači:

```sh
printf '\e]52;c;%s\a' "$(printf hello | base64)"
```

Pokud dorazí `hello`, funguje i kopírování z Navigatoru. Pokud ne, váš terminál OSC 52 ignoruje.

OSC 52 umí schránku také *číst*, ale většina terminálů to odmítne nebo se vás nejprve zeptá, proto pro vkládání
dovnitř používejte klávesu terminálu pro vložení.

### Oběma směry: přesměrování X11

ssh dokáže přenášet spojení X11 ze serveru zpět na váš počítač. Server pak dostane `DISPLAY`, který vede k vašemu
pracovnímu prostředí, a nástroj pro schránku Navigatoru na serveru dosáhne na **vaši** schránku, pro kopírování
i vkládání, bez ohledu na to, co podporuje váš terminál.

Potřebujete:

- **Na svém počítači**: X server. Každé pracovní prostředí X11 jej má; ve Waylandu tuto práci odvede XWayland, který
  schránku sdílí s programy pro Wayland.
- **Na serveru**: `xclip` (nebo `xsel`) a `xauth` (`sudo apt install xclip xauth`, nebo `sudo dnf install xclip
  xorg-x11-xauth`) a `X11Forwarding yes` v `/etc/ssh/sshd_config`, což většina distribucí již nastavuje. Ověříte to
  příkazem `sudo sshd -T | grep -i x11forwarding`.

Potom se připojte s volbou **`-Y`**:

```sh
ssh -Y user@server
```

Poprvé se může objevit `/usr/bin/xauth: file /home/user/.Xauthority does not exist`. Je to neškodné: `xauth`
soubor vytvoří a zpráva se už neobjeví. Ověření, že vše funguje:

```sh
echo $DISPLAY                            # something like localhost:10.0
echo hello | xclip -selection clipboard  # then paste on your computer
```

Navigator spusťte z téže relace se zapnutou volbou *Systémová schránka*. Chcete-li přesměrovávat X11 při každém
připojení k tomuto serveru, přidejte toto do `~/.ssh/config` na svém počítači:

```
Host server
    ForwardX11 yes
    ForwardX11Trusted yes
```

Co je dobré vědět:

- **Bezpečnost.** `-Y` svěřuje serveru vaši relaci X: program na něm nebo kdokoli, kdo tam má práva roota, může během
  vašeho připojení číst vaše stisky kláves, vaši obrazovku a vaši schránku. Používejte to jen se servery, kterým
  důvěřujete. Prosté `-X` server omezuje, ale omezení může také zabránit tomu, aby `xclip` četl vaši schránku, takže
  vkládání nemusí fungovat.
- **Vkládání má krátké zpoždění.** Každé vložení v Navigatoru spustí na serveru `xclip`, který načte vaši schránku
  přes síť. Několik set milisekund je přes internet normální. Klávesa terminálu pro vložení se této cestě tam a zpět
  vyhne. Pokud načítání trvá déle než 2 sekundy, Navigator to vzdá a vloží svou vlastní poslední kopii.
- **Kopie může po odpojení zmizet.** Zkopírovaný text dál poskytuje `xclip` ze serveru, takže pokud jej budete
  potřebovat i potom, vložte jej před odhlášením někam na svém počítači.

### V tmux nebo screen

V **tmux** dovolte tmux předávat požadavky OSC 52 na kopírování vašemu terminálu tím, že do `~/.tmux.conf` přidáte:

```
set -g set-clipboard on
```

Přesměrování X11 funguje v tmux, pokud byla relace tmux spuštěna z relace ssh s přesměrováním. Relace vytvořená dříve
nebo znovu připojená z nového spojení si ponechává starý `DISPLAY`. Spusťte v ní `export DISPLAY=...` s novou
hodnotou, nebo spusťte Navigator v novém okně tmux.

Pokud terminál při kopírování vypisuje nesmysly, můžete cestu přes terminál vypnout tím, že Navigator spustíte
příkazem `NAVKIT_CLIPBOARD=off nav`.

## Řešení problémů

**Kopírování nic nedělá, nebo text nedorazí do jiných programů.**
Není nainstalován žádný nástroj pro schránku a váš terminál požadavek Navigatoru ignoruje. Nainstalujte `xclip`
nebo `wl-clipboard` (viz [Rychlý start](#rychlý-start)).

**Vložení vloží starý text, ne to, co jsem právě zkopíroval v jiném programu.**
Navigator nemohl přečíst schránku pracovního prostředí a použil svou vlastní poslední kopii. Nainstalujte nástroj
pro schránku. V Ghostty můžete také nastavit `clipboard-read = allow`. Do té doby používejte klávesu terminálu pro
vložení (Ctrl+Shift+V).

**Shift+Ins vloží něco jiného než Ctrl+V.**
Váš terminál zachytil Shift+Ins a místo schránky vložil *primární výběr* (text, který jste naposledy kdekoli
označili). V Ghostty zrušte jeho přiřazení, jak je uvedeno výše. V xfce4-terminal a GNOME Terminal používejte Ctrl+V.

**Klávesa nedělá vůbec nic.**
Váš terminál nebo pracovní prostředí si tu klávesu nejspíš ponechává. Ze zdrojového stromu Navigatoru můžete zjistit,
co skutečně přichází:

```sh
./venv/bin/python tools/keyprobe.py
```

Stiskněte klávesu. Pokud se nic nevypíše, terminál si ji ponechal. Program ukončíte dvojím stisknutím `q`. Použijte
jinou z výše uvedených kláves, nebo si přiřaďte vlastní (další oddíl).

**Přes ssh zkopírovaný text nikdy nedorazí na můj počítač.**
Server nemá pracovní prostředí a váš místní terminál ignoruje OSC 52. Použijte přesměrování X11 (`ssh -Y`) nebo
terminál, který OSC 52 podporuje; viz [Na vzdáleném serveru přes ssh](#na-vzdáleném-serveru-přes-ssh).

**Přes ssh vkládání chvíli trvá.**
S přesměrováním X11 každé vložení načítá vaši schránku přes síť. Pro text z vašeho počítače používejte klávesu
terminálu pro vložení (Ctrl+Shift+V); cestu tam a zpět nepotřebuje.

**V jednom terminálu to funguje a v jiném ne.**
To se dá čekat. Vyhledejte daný terminál v [Poznámkách k terminálům](#poznámky-k-terminálům).

## Změna kláves

Každou klávesu si můžete změnit v **Volby > Konfigurace > Klávesové zkratky**, nebo v
`~/.config/navigator/keybindings.ini`. Příkaz může mít několik kláves oddělených čárkami:

```ini
clipboard_cut = shift+delete, ctrl+x, ctrl+alt+x
clipboard_copy = ctrl+insert, ctrl+c, ctrl+alt+c
clipboard_paste = shift+insert, ctrl+v, ctrl+alt+v
```

Klávesa může na stejném místě patřit jen jednomu příkazu. Chcete-li v editoru dát Ctrl+C něčemu jinému, nejprve ji
odeberte z `clipboard_copy`.

Navigator soubor při prvním spuštění zapíše se všemi výchozími hodnotami a pak zachovává to, co je v něm zapsáno.
Pokud je váš soubor starší než změna výchozích hodnot, ponechá si vaše staré klávesy. Vyberte příkaz v dialogovém
okně *Klávesové zkratky* a stiskněte **Výchozí**, abyste získali nové.
