# Kopîkirin û pêvekirin di Navigator de

Kopîkirin û pêvekirin di bernameyeke termînalê de ne wekî xuya dike hêsan e. Navigator paceyeke xwe nîne, ji ber vê nikare rasterast bi panoya sermaseya te re biaxive, wekî edîtoreke grafîkî dikare. Du rêyên wî yên gihîştina wê hene:

- **Amûreke biçûk a panoyê** ku li ser komputera te hatiye sazkirin (`xclip` an `xsel` li ser X11, `wl-clipboard` li ser Wayland). Navigator nivîsê dide amûrê, û amûr wê datîne panoyê. Ev rêya pêbawer e.
- **Termînala te.** Navigator dikare ji termînalê bixwaze ku nivîsê deyne panoyê, an ji wir bixwîne. Hin termînal vê dikin, hin pêşî ji te dipirsin, û hin daxwazê bi tevahî paşguh dikin.

Ji bilî vê, termînal hin bişkojkan ji bo xwe digirin, ji ber vê bişkojka ku di termînalekê de kopî dike dibe ku tu carî negihîje Navigator di ya din de. Ev rêber rave dike ka li ku çi dixebite, û çawa her tişt were sazkirin da ku bi tenê bixebite.

## Destpêka bilez

1. **Amûreke panoyê saz bike.** Bibîne tu kîjan cureyê danişîna sermaseyê dimeşînî:

   ```sh
   echo $XDG_SESSION_TYPE
   ```

   Paşê amûra wê saz bike:

   | Danişîn   | Debian, Ubuntu, Mint          | Fedora                         |
   |-----------|-------------------------------|--------------------------------|
   | `x11`     | `sudo apt install xclip`      | `sudo dnf install xclip`       |
   | `wayland` | `sudo apt install wl-clipboard` | `sudo dnf install wl-clipboard` |

   `xsel` wekî `xclip` dixebite; tenê yek ji wan lazim e.

2. **Di edîtorê de Ctrl+C, Ctrl+X û Ctrl+V bi kar bîne.** Ew di her termînala ku heta niha hatiye ceribandin de dixebitin.

3. **Heke tu Ghostty bi kar tînî**, van rêzan li `~/.config/ghostty/config` (an `config.ghostty`) zêde bike û Ghostty ji nû ve bide destpêkirin:

   ```
   keybind = ctrl+insert=unbind
   keybind = shift+insert=unbind
   ```

Ev e ya ku piraniya mirovan hewce dike. Beşa mayî ya vê rêberê hûrgiliyên li pişt wê ne. Navigator li ser serverekî bi ssh dimeşînî? Binêre [Li ser serverekî dûr bi ssh](#li-ser-serverekî-dûr-bi-ssh).

## Bişkojk

Bişkojk bi wê ve girêdayî ne ku tu li ku yî di Navigator de.

### Di edîtorê de (F4)

| Ji bo                                      | Bitikîne                            |
|--------------------------------------------|-------------------------------------|
| Kopî bike                                  | **Ctrl+C**, Ctrl+Ins an Ctrl+Alt+C  |
| Jê bike                                    | **Ctrl+X**, Shift+Del an Ctrl+Alt+X |
| Pê ve bike                                 | **Ctrl+V**, Shift+Ins an Ctrl+Alt+V |
| Bloka nîşankirî bêyî kopîkirinê jê bibe    | Ctrl+Del                            |

Her çar jî li jora menuya **Edîtor** in (li ser rêza menuyê dema edîtorek çalak be).

Kopîkirin û jêkirin li ser bloka nîşankirî dixebitin. Da ku blokekê nîşan bikî, Shift bigire dema nîşankerê dixebitînî, an bi mişkê bikişîne.

Sê komên bişkojkan hene ji ber ku tu komek nikare li her derê bixebite:

- **Ctrl+Ins / Shift+Del / Shift+Ins** bişkojkên orîjînal ên DOS Navigator in. Hin termînal Ctrl+Ins û Shift+Ins ji bo xwe digirin (binêre [Nîşeyên termînalan](#nîşeyên-termînalan)).
- **Ctrl+C / Ctrl+X / Ctrl+V** bişkojkên ku her bernameyeke din bi kar tîne ne.
- **Ctrl+Alt+C / Ctrl+Alt+X / Ctrl+Alt+V** komeke yedek e, heke termînal an sermaseya te ya din bigire.

> **Ji DOS Navigator tê?** Edîtora wî Ctrl+C, Ctrl+X û Ctrl+V ji bo Page Down, nîşankera berjêr û guhêrkera têxistin/serdanînê bi kar dianî (bişkojkên WordStar). Navigator wan li şûna wê ji bo panoyê bi kar tîne. PgDn, Down û Ins hê jî wan karan dikin. Bişkojkên din ên WordStar (Ctrl+K…, Ctrl+Q…, Ctrl+E, Ctrl+S û hwd.) jî bi pêşdanasînê girêdayî nînin; `keybindings_wordstar.ini` ji Vebijark > Veavakirin > Girêdanên bişkojkan > Bar bike bar bike da ku vegerin, an `keybindings_dn151.ini` da ku Ctrl+C/X/V ya DN jî hebe.

### Di rêzên têketinê yên diyalogan û li ser rêza fermanê de

| Ji bo     | Bitikîne                                                                                             |
|-----------|------------------------------------------------------------------------------------------------------|
| Kopî bike | Ctrl+Ins: hilbijartinê kopî dike, an tevahiya rêzê heke tiştek nehatibe hilbijartin. Ctrl+C hilbijartinekê kopî dike. |
| Jê bike   | Shift+Del                                                                                            |
| Pê ve bike | Shift+Ins an Ctrl+V                                                                                 |

Da ku nivîsekê di rêzekê de hilbijêrî, Shift bigire dema nîşankerê dixebitînî, an bi mişkê bikişîne.

Li ser rêza fermanê ya di bin panelan de, **Ctrl+E û Ctrl+X di dîroka fermanan de paş û pêş diçin**, ji ber vê Ctrl+X li wir jê nake.

### Di konsolê de (Ctrl+O)

Nivîsê bi kişandina mişkê hilbijêre, an peyvekê du-tikandin bike. Paşê:

| Ji bo     | Bitikîne                                                                |
|-----------|-------------------------------------------------------------------------|
| Kopî bike | Ctrl+Ins, an Ctrl+C dema tu bername naxebite                            |
| Pê ve bike | Bişkojka pêvekirinê ya termînala te (bi gelemperî Ctrl+Shift+V), an tikandina navîn |

Dema bernameyek di konsolê de dixebite, Ctrl+C diçe wê bernameyê (bi gelemperî da ku wê bisekinîne), wekî tu hêvî dikî. Nivîsa ku tu pê ve dikî jî diçe bernameya xebitî.

### Rêyên din ên kopîkirinê

- **Hesabker**: bişkojka *Kopî* (Classic) û *Hesabker > Kopî bike* (her rû) encamê datînin panoyê.
- **Girtina dîmenderê** (Alt+Shift+Ins): deverê bi tîran û Shift+tîran bilivîne û mezin bike, paşê Enter bitikîne da ku wê beşa dîmenderê wekî nivîs kopî bike -- an deverê bi mişkê bikişîne, û gava tu berdidî tê kopî kirin. Esc an tikandina rastê bêyî kopîkirinê derdikeve.
- **Berhevoka stûnê** (Alt+Ins di edîtorê de, bi blokên vertîkal vekirî): hejmarên di stûna nîşankirî de li hev dike û tevahiyê datîne panoyê.

## Mişk û hilbijartina seretayî

Li ser Linux bi rastî du pano hene:

- **pano**, ku bi Kopîkirinê tê tijîkirin û bi Pêvekirinê tê xwendin;
- **hilbijartina seretayî**, ku tenê bi hilbijartina nivîsê tê tijîkirin û bi bişkojka navîn a mişkê tê pê ve kirin.

Navigator heman peymanê dişopîne. Dema tu li ser nivîsê di edîtorê, konsolê an rêzeke têketinê de dikişînî, ew dibe hilbijartina seretayî, û **tikandina navîn** hilbijartina seretayî pê ve dike. **Du-tikandin** peyvekê hilbijêre.

Ji ber ku Navigator bi xwe mişkê bi kar tîne, hilbijartina mişkê ya termînala te dema Navigator dixebite ne di dest de ye. Ku tu wê bi her awayî bi kar bînî (da ku nivîsê bi awayê termînalê hilbijêrî, an menuya wê ya bi tikandina rastê bigihînî), dema kişandin an tikandinê **Shift bigire**. Ev di piraniya termînalan de dixebite.

## Pêvekirina termînala te

Termînala te bişkojkeke xwe ya pêvekirinê heye, bi gelemperî **Ctrl+Shift+V**, û tomareke Pêvekirinê di menuya xwe de. Ew pêvekirin ji hêla termînalê ve tê kirin: ew panoya sermaseyê di Navigator de dinivîse wekî ku te nivîsîbe. Bêyî ku mîhengên Navigator çi bin û amûreke panoyê saz be an na dixebite.

Ji ber vê nivîsa ku di bernameyeke din de hatiye kopî kirin dikare baş pê ve bibe lê kopîkirina *ji Navigator derve* nexebite: alî yekem karê termînalê ye, ya duyem karê Navigator e.

## Mîhenga "Panoya pergalê"

**Vebijark > Veavakirin > Rêkxistina pergalê > Panoya pergalê**

- **Vekirî** (pêşdanasîn): Kopîkirin nivîsê datîne panoya sermaseya te, da ku bernameyên din bikaribin pê ve bikin, û Pêvekirin panoya sermaseyê dixwîne.
- **Girtî**: Navigator panoyeke taybet a xwe digire, wekî DOS Navigator dikir. Tiştê tu kopî dikî ji Navigator dernakeve. Pêvekirina termînala te (Ctrl+Shift+V) hê jî ya ku panoya sermaseyê digire tîne hundir.

Navigator her dem kopiyeke xwe ya tiştê te herî dawî kopî kir diparêze, bi her awayê vê hatibe sazkirin.

## Nîşeyên termînalan

Hin termînal bişkojkan ji bo xwe digirin berî ku Navigator wan bibîne, û ew cuda dibin ka bernameyekê dihêlin panoyê bi kar bîne an na.

| Termînal                                  | Ji bo xwe digire                              | Dihêle Navigator panoyê bi kar bîne | Çi bike                                  |
|-------------------------------------------|-----------------------------------------------|----------------------------------|------------------------------------------|
| **Ghostty**                               | Ctrl+Ins, Shift+Ins, Shift+PgUp/PgDn/Home/End | Kopî: erê. Pêvekirin: pêşî dipirse | Bişkojkan unbind bike (li jêr)          |
| **xfce4-terminal, GNOME Terminal, Tilix** | Ctrl+Ins, Shift+Ins (nayê guhertin)           | Na                               | Amûreke panoyê saz bike; Ctrl+C/X/V bi kar bîne |
| **PyCharm û termînalên din ên JetBrains** | –                                             | Na                               | Amûreke panoyê saz bike                  |

### Ghostty

Ghostty bi pêşdanasînê **Ctrl+Ins** ji bo kopîkirina hilbijartina xwe û **Shift+Ins** ji bo pêvekirina hilbijartina seretayî bi kar tîne, ji ber vê ew bişkojk tu carî nagihîjin Navigator. Ew Shift+PgUp, Shift+PgDn, Shift+Home û Shift+End jî ji bo gerê bi kar tîne, ku edîtor ji bo nîşankirina nivîsê hewce dike. Vê li pelê veavakirinê yê Ghostty zêde bike û Ghostty ji nû ve bide destpêkirin (her paceyê bigire; tabeke nû ne bes e):

```
keybind = ctrl+insert=unbind
keybind = shift+insert=unbind
keybind = shift+page_up=unbind
keybind = shift+page_down=unbind
keybind = shift+home=unbind
keybind = shift+end=unbind
```

Tu hê jî dikarî di Ghostty bi xwe de bi Ctrl+Shift+C û Ctrl+Shift+V kopî û pê ve bikî.

Ghostty berî ku bername bikaribe panoyê *bixwîne* destûrê dipirse. Heke amûreke panoyê saz nekiribe, Navigator li bendê namîne ku tu bersivê bidî û kopiya xwe ya dawîn pê ve dike. Da ku Navigator bêyî pirsê panoyê bixwîne, zêde bike:

```
clipboard-read = allow
```

Da ku bibînî Ghostty kîjan bişkojkan girêdide, `ghostty +list-keybinds --default` bimeşîne.

### xfce4-terminal, GNOME Terminal, Tilix

Ev termînal hemû li ser heman pirtûkxaneyê (VTE) hatine çêkirin, ku **Ctrl+Ins** (kopîkirin) û **Shift+Ins** (pêvekirina hilbijartina seretayî) bi xwe dike. Mîhengek tune ku van bişkojkan paş bide, ji ber vê li şûna wan **Ctrl+C / Ctrl+X / Ctrl+V** (an Ctrl+Alt+C / X / V) bi kar bîne.

Ew daxwazên bernameyekê ji bo bikaranîna panoyê jî paşguh dikin, ji ber vê **ji bo kopîkirina ji Navigator derve amûreke panoyê pêwîst e**.

Di **xfce4-terminal** de, *Edit > Preferences > Advanced* jî veke û **Disable all menu access keys** û **Disable menu shortcut key** vekirî bike. Wekî din termînal menuyên xwe bi Alt+E, Alt+F, Alt+V, Alt+T, Alt+B, Alt+H û F10 vedike, ku Navigator bi kar tîne. Ev bi panoyê re ne têkildar e, lê tiştê din e ku tu pê re rû bi rû dimînî.

### PyCharm û IDEyên din ên JetBrains

Termînala hundirîn daxwazên bernameyekê ji bo bikaranîna panoyê paşguh dike, ji ber vê amûreke panoyê saz bike. Dema *Panoya pergalê* girtî be, kopîkirin û pêvekirin di hundirê Navigator de bêyî wê dixebitin.

## Bêyî amûreke panoyê

Navigator bêyî amûreke panoyê hê jî dixebite:

- Kopîkirin û pêvekirin **di hundirê Navigator de** dixebitin. Dema panoya sermaseyê nayê xwendin, Navigator kopiya xwe ya dawîn pê ve dike. Cara yekem ku ev diqewime, peyamek pêşniyar dike ku amûreke panoyê saz bikî.
- Kopîkirin **ji Navigator derve** ji bo bernameyên din tenê dixebite heke termînala te daxwazê qebûl bike (Ghostty dike; xfce4-terminal, GNOME Terminal û PyCharm nakin).
- Pêvekirin **di Navigator de** ji bernameyên din her dem bi bişkojka pêvekirinê ya termînala te (Ctrl+Shift+V) dixebite.

Aloziyek heye ku Pêvekirina Navigator wê hingê dibe ku *tiştê te herî dawî di Navigator de kopî kir* pê ve bike, ne tiştê te ji ber ve di bernameyeke din de kopî kir.

## Li ser serverekî dûr bi ssh

Dema tu Navigator li ser makîneyeke din bi ssh dimeşînî, Navigator *li wir* dixebite, lê panoya tu dixwazî li ser komputera *te* ye. Amûreke panoyê li ser server bi tena serê xwe nikare alîkarî bike: server sermaseyek nîne, ji ber vê `xclip` li wir cihekî nîne ku nivîsê deyne. Sê rê hene ku valahiyê pir bikin, û tu dikarî ji yekê zêdetir bi kar bînî.

**Kopîkirin û pêvekirin di hundirê Navigator de her dem dixebitin**, bêyî ku tu çi saz bikî. Dema panoya li ser komputera te nayê gihîştin, Navigator kopiya xwe ya dawîn pê ve dike.

### Pêvekirin: bişkojka pêvekirinê ya termînala te

Pêvekirina termînala te (bi gelemperî **Ctrl+Shift+V**, an menuya wê) panoya te ya herêmî di danişîna ssh de dinivîse. Sazkirin naxwaze û rêya herî bilez e ku nivîsê ji komputera xwe bînî hundir, ji ber ku tiştek ne hewce ye ku vegere da ku wê bîne. Bişkojkên Pêvekirinê yên Navigator tenê ji bo nivîsa ku te di hundirê Navigator de kopî kir pêwîst in.

### Kopîkirin: termînala te (OSC 52)

Navigator ji termînala te ya herêmî dixwaze ku nivîsa kopîkirî deyne panoya te, bi taybetmendiyeke termînalê ya bi navê OSC 52. Daxwaz wekî her derketineke din di girêdana ssh de diçe, ji ber vê li ser server tiştek naxwaze. Ka dixebite an na bi termînala te ya **herêmî** ve girêdayî ye:

| Termînal                                  | Kopîkirin derve                                  |
|-------------------------------------------|--------------------------------------------------|
| Ghostty, WezTerm, foot                    | Dixebite                                         |
| kitty                                     | Dixebite (`clipboard_control` divê `write-clipboard` bihêle, wekî bi pêşdanasînê dike) |
| Alacritty                                 | Dixebite (`osc52` di `[terminal]` de nabe `Disabled` be) |
| xfce4-terminal, GNOME Terminal, Tilix     | Nayê piştgirî kirin; X11 forwarding bi kar bîne (li jêr) |
| PyCharm û termînalên din ên JetBrains     | Nayê piştgirî kirin                              |

Da ku termînala xwe bêyî Navigator biceribînî, vê li ser server bimeşîne û paşê li ser komputera xwe pê ve bike:

```sh
printf '\e]52;c;%s\a' "$(printf hello | base64)"
```

Heke `hello` bigihîje, kopîkirina ji Navigator derve jî dixebite. Heke negihîje, termînala te OSC 52 paşguh dike.

OSC 52 dikare panoyê *bixwîne* jî, lê piraniya termînalan red dikin an pêşî dipirsin, ji ber vê ji bo pêvekirina hundir bişkojka pêvekirinê ya termînalê bi kar bîne.

### Her du alî: X11 forwarding

ssh dikare girêdanên X11 ji server ber bi komputera te ve bibe. Server paşê `DISPLAY`ekê distîne ku digihîje sermaseya te, û amûra panoyê ya Navigator li ser server digihîje panoya **te**, ji bo kopîkirin û pêvekirinê, bêyî ku termînala te çi piştgirî bike.

Tu hewce dikî:

- **Li ser komputera te**: serverekî X. Her sermaseyeke X11 yek heye; li ser Wayland, XWayland kar dike û panoyê bi bernameyên Wayland re parve dike.
- **Li ser server**: `xclip` (an `xsel`) û `xauth` (`sudo apt install xclip xauth`, an `sudo dnf install xclip xorg-x11-xauth`), û `X11Forwarding yes` di `/etc/ssh/sshd_config` de, ku piraniya dîstroyan jixwe datînin. Bi `sudo sshd -T | grep -i x11forwarding` kontrol bike.

Paşê bi **`-Y`** girê bide:

```sh
ssh -Y user@server
```

Cara yekem, dibe ku tu `/usr/bin/xauth: file /home/user/.Xauthority does not exist` bibînî. Ev bê zirar e: `xauth` pelê çêdike û peyam venagere. Da ku kontrol bikî ka dixebite:

```sh
echo $DISPLAY                            # something like localhost:10.0
echo hello | xclip -selection clipboard  # then paste on your computer
```

Navigator ji heman danişînê dest pê bike, bi *Panoya pergalê* vekirî. Da ku her gava tu bi wî serverî ve girêdidî X11 forward bibe, vê li `~/.ssh/config` ya li ser komputera xwe zêde bike:

```
Host server
    ForwardX11 yes
    ForwardX11Trusted yes
```

Tiştên ku divê bizanî:

- **Ewlehî.** `-Y` server di danişîna te ya X de bawer dike: bernameyek li ser wî, an her kesê ku li wir root be, dikare bişkojkên te, dîmendera te û panoya te bixwîne heta tu girêdayî yî. Tenê bi serverên ku tu pê bawer î bi kar bîne. `-X` ya sade server sînordar dike, lê sînorkirin dikare `xclip` ji xwendina panoya te jî rawestîne, ji ber vê dibe ku pêvekirin nexebite.
- **Pêvekirin hinekî dereng dimîne.** Her pêvekirina Navigator `xclip` li ser server dide destpêkirin, ku panoya te di tora xwe de tîne. Çend sed milîçirk li ser înternetê asayî ye. Bişkojka pêvekirinê ya termînala te ji vê geryanê bi dûr dikeve. Heke anîn ji 2 çirkeyan dirêjtir bidome, Navigator dest ji wê berdide û kopiya xwe ya dawîn pê ve dike.
- **Kopiyek dikare winda bibe dema tu qut dikî.** `xclip` nivîsa kopîkirî ji server didomîne, ji ber vê heke tu piştî derketinê hewce dikî, wê li cihekî li ser komputera xwe pê ve bike berî ku derkevî.

### Di tmux an screen de

Di nav **tmux** de, bila tmux daxwazên kopîkirinê yên OSC 52 bigihîne termînala te bi zêdekirina vê li `~/.tmux.conf`:

```
set -g set-clipboard on
```

X11 forwarding di tmux de dixebite heta danişîna tmux ji danişîneke ssh bi forwarding hatibe destpêkirin. Danişîna ku berê hatibe çêkirin, an ji girêdaneke nû ve were girêdan, `DISPLAY` ya kevn diparêze. Li wir `export DISPLAY=...` bi nirxa nû bimeşîne, an Navigator di paceya tmux ya nû de dest pê bike.

Heke termînalek dema tu kopî dikî zibil çap dike, tu dikarî rêya termînalê bi destpêkirina Navigator bi `NAVKIT_CLIPBOARD=off nav` bigirî.

## Çareserkirina pirsgirêkan

**Kopîkirin tiştekî nake, an nivîs negihîje bernameyên din.**
Amûreke panoyê saz nekirî ye, û termînala te daxwaza Navigator paşguh dike. `xclip` an `wl-clipboard` saz bike (binêre [Destpêka bilez](#destpêka-bilez)).

**Pêvekirin nivîsa kevn pê ve dike, ne ya ku min nû di bernameyeke din de kopî kir.**
Navigator nikaribû panoya sermaseyê bixwîne û kopiya xwe ya dawîn bi kar anî. Amûreke panoyê saz bike. Di Ghostty de tu dikarî `clipboard-read = allow` jî deynî. Heta wê demê, bişkojka pêvekirinê ya termînala xwe (Ctrl+Shift+V) bi kar bîne.

**Shift+Ins tiştekî cuda ji Ctrl+V pê ve dike.**
Termînala te Shift+Ins girt û *hilbijartina seretayî* (nivîsa te herî dawî li her derê ronî kir) li şûna panoyê pê ve kir. Di Ghostty de, wê wekî li jor hate nîşandan unbind bike. Di xfce4-terminal û GNOME Terminal de, Ctrl+V bi kar bîne.

**Bişkojkek tiştekî nake.**
Termînal an sermaseya te dibe ku wê bişkojkê ji bo xwe bigire. Ji kopiya çavkaniya Navigator tu dikarî bibînî çi bi rastî digihîje:

```sh
./venv/bin/python tools/keyprobe.py
```

Bişkojkê bitikîne. Heke tiştek neyê çap kirin, termînal girt. `q` du caran bitikîne da ku derkevî. Yekî din ji bişkojkên li jor lîste kirî bi kar bîne, an yê xwe girê bide (beşa paşê).

**Bi ssh, nivîsa kopîkirî tu carî nagihîje komputera min.**
Server sermaseyek nîne, û termînala te ya herêmî OSC 52 paşguh dike. X11 forwarding (`ssh -Y`) bi kar bîne, an termînaleke ku OSC 52 piştgirî dike; binêre [Li ser serverekî dûr bi ssh](#li-ser-serverekî-dûr-bi-ssh).

**Bi ssh, pêvekirin demekê digire.**
Bi X11 forwarding, her pêvekirin panoya te di tora xwe de tîne. Ji bo nivîsa ji komputera xwe bişkojka pêvekirinê ya termînala xwe (Ctrl+Shift+V) bi kar bîne; ew geryanê naxwaze.

**Di termînalekê de dixebite û di yeke din de na.**
Ev tê hêvîkirin. Wê termînalê di [Nîşeyên termînalan](#nîşeyên-termînalan) de kontrol bike.

## Guhertina bişkojkan

Her bişkojk ya te ye ku biguherînî, di **Vebijark > Veavakirin > Girêdanên bişkojkan** de, an di `~/.config/navigator/keybindings.ini` de. Fermanek dikare çend bişkojk hebe, bi komayê têne cuda kirin:

```ini
clipboard_cut = shift+delete, ctrl+x, ctrl+alt+x
clipboard_copy = ctrl+insert, ctrl+c, ctrl+alt+c
clipboard_paste = shift+insert, ctrl+v, ctrl+alt+v
```

Bişkojkek di heman cihî de tenê dikare ji fermanekê re be. Da ku Ctrl+C di edîtorê de bidî tiştekî din, pêşî wê ji `clipboard_copy` bigire.

Navigator pelê bi hemû pêşdanasînên xwe dinivîse dema cara yekem dest pê dike, û tiştê li wir hatiye nivîsandin diparêze. Heke pelê te ji guhertina pêşdanasînan kevntir be, bişkojkên te yên kevn diparêze. Ferman di diyaloga Girêdanên bişkojkan de hilbijêre û **Pêşdanasîn** bitikîne da ku yên nû bigire.
