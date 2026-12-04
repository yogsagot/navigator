# Navigator-da göçürmek we goýmak

Terminal programmasynda göçürmek we goýmak görünişi ýaly ýönekeý däl. Navigator-yň öz penjiresi ýok, şonuň üçin
grafiki redaktoryň edişi ýaly iş stolyňyzyň buferi bilen göni gepleşip bilmeýär. Oňa ýetmegiň iki ýoly bar:

- **Kiçijik bufer guraly**, kompýuteriňizde gurlan (X11-de `xclip` ýa-da `xsel`, Wayland-da `wl-clipboard`).
  Navigator teksti gurala berýär, gural bolsa ony buferiň içine goýýar. Bu ygtybarly ýoldur.
- **Siziň terminalyňyz.** Navigator terminaldan teksti buferiň içine goýmagy ýa-da ony yzyna okamagy haýyş edip biler.
  Käbir terminallar muny edýär, käbirleri ilki sizden soraýar, käbirleri bolsa haýyşy bütinleý äsgermezlik edýär.

Mundan başga-da, terminallar käbir düwmeleri özleri üçin saklaýar, şonuň üçin bir terminalda göçürýän düwme beýlekisinde
Navigator-a hiç haçan ýetmän biler. Bu gollanma nämäniň nirede işleýändigini we hemmesiniň özbaşdak işlemegi üçin
nähili sazlamalydygyny düşündirýär.

## Çalt başlamak

1. **Bufer guralyny guruň.** Haýsy görnüşli iş stoly sessiýasyny ulanýandygyňyzy anyklaň:

   ```sh
   echo $XDG_SESSION_TYPE
   ```

   Soň oňa degişli guralyny guruň:

   | Sessiýa   | Debian, Ubuntu, Mint          | Fedora                         |
   |-----------|-------------------------------|--------------------------------|
   | `x11`     | `sudo apt install xclip`      | `sudo dnf install xclip`       |
   | `wayland` | `sudo apt install wl-clipboard` | `sudo dnf install wl-clipboard` |

   `xsel` `xclip` ýaly işleýär; diňe birine zerurlyk bar.

2. **Redaktorda Ctrl+C, Ctrl+X we Ctrl+V ulanyň.** Olar şu wagta çenli synag edilen her terminalda işleýär.

3. **Ghostty ulanýan bolsaňyz**, şu setirleri `~/.config/ghostty/config` (ýa-da `config.ghostty`) faýlyna goşuň we
   Ghostty-ni täzeden başladyň:

   ```
   keybind = ctrl+insert=unbind
   keybind = shift+insert=unbind
   ```

Köp adama gerek bolan zat şudur. Bu gollanmanyň galan bölegi onuň jikme-jiklikleridir. Navigator-y serwerde ssh arkaly
işledýärsiňizmi? [Ssh arkaly uzakdaky serwerde](#ssh-arkaly-uzakdaky-serwerde) bölümine serediň.

## Düwmeler

Düwmeler Navigator-da nirededigiňize bagly.

### Redaktorda (F4)

| Näme etmeli                               | Basyň                               |
|--------------------------------------------|-------------------------------------|
| Göçürmek                                   | **Ctrl+C**, Ctrl+Ins ýa-da Ctrl+Alt+C  |
| Kesmek                                     | **Ctrl+X**, Shift+Del ýa-da Ctrl+Alt+X |
| Goýmak                                     | **Ctrl+V**, Shift+Ins ýa-da Ctrl+Alt+V |
| Bellenen bloky göçürmän pozmak             | Ctrl+Del                            |

Dördüsi hem **Redaktor** menýusynyň ýokarsynda bar (redaktor işjeň wagty menýu zolagynda).

Göçürmek we Kesmek bellenen blokda işleýär. Blok bellemek üçin kursory süýşürýän wagtyňyz Shift basyp duruň ýa-da syçan
bilen süýräň.

Düwmeleriň üç toplumy bar, sebäbi hiç bir toplum hemme ýerde işlemeýär:

- **Ctrl+Ins / Shift+Del / Shift+Ins** DOS Navigator-yň asyl düwmeleridir. Käbir terminallar Ctrl+Ins we Shift+Ins
  düwmelerini özleri üçin saklaýar ([Terminal bellikleri](#terminal-bellikleri) bölümine serediň).
- **Ctrl+C / Ctrl+X / Ctrl+V** beýleki her programmanyň ulanýan düwmeleridir.
- **Ctrl+Alt+C / Ctrl+Alt+X / Ctrl+Alt+V** terminalyňyz ýa-da iş stolyňyz beýleki ikisini alan ýagdaýy üçin goşmaça
  toplumdyr.

> **DOS Navigator-dan geldiňizmi?** Onuň redaktory Ctrl+C, Ctrl+X we Ctrl+V düwmelerini Page Down, aşak süýşürmek we
> goşmak/üstünden ýazmak çalşygy üçin ulanýardy (WordStar düwmeleri). Navigator olary bufer üçin ulanýar. PgDn, Down we
> Ins entek şol işleri edýär. Beýleki WordStar düwmeleri (Ctrl+K…, Ctrl+Q…, Ctrl+E, Ctrl+S we şuňa meňzeşler)
> hem ilkibaşdaky ýagdaýda baglanmandyr; olary yzyna almak üçin Parametrler > Konfigurasiýa > Düwme baglamalary > Ýüklemek
> bilen `keybindings_wordstar.ini` ýükläň, ýa-da DN-iň Ctrl+C/X/V düwmelerini hem almak üçin `keybindings_dn151.ini`
> ýükläň.

### Dialogyň girizme setirlerinde we buýruk setirinde

| Näme etmeli | Basyň                                                                                                |
|-------|------------------------------------------------------------------------------------------------------|
| Göçürmek  | Ctrl+Ins: saýlanany ýa-da hiç zat saýlanmasa, bütin setiri göçürýär. Ctrl+C saýlanany göçürýär. |
| Kesmek    | Shift+Del                                                                                            |
| Goýmak    | Shift+Ins ýa-da Ctrl+V                                                                                |

Setirde tekst saýlamak üçin Shift basyp kursory süýşüriň ýa-da syçan bilen süýräň.

Panelleriň aşagyndaky buýruk setirinde **Ctrl+E we Ctrl+X buýruk taryhynda yza we öňe gidýär**, şonuň üçin Ctrl+X
ol ýerde kesmeýär.

### Konsolda (Ctrl+O)

Teksti syçan bilen süýräp ýa-da sözüň üstünde goşa basyp saýlaň. Soň:

| Näme etmeli | Basyň                                                                   |
|-------|-------------------------------------------------------------------------|
| Göçürmek  | Ctrl+Ins, ýa-da hiç bir programma işlemeýän wagty Ctrl+C                |
| Goýmak | Terminalyňyzyň öz goýmak düwmesi (adatça Ctrl+Shift+V), ýa-da orta basyş |

Konsolda programma işleýän wagty Ctrl+C şol programma gidýär (adatça ony duruzmak üçin), garaşylyşy ýaly. Goýan tekstiňiz
hem işleýän programma gidýär.

### Göçürmegiň beýleki ýollary

- **Kalkulýator**: *Göçür* düwmesi (Classic) we *Kalkulýator > Göçürmek* (her görnüşde) netijäni buferiň içine goýýar.
- **Ekran tutujy** (Alt+Shift+Ins): meýdanyň ýerini we ölçegini strelkalar we Shift+strelkalar bilen üýtgediň, soň
  ekranyň şol bölegini tekst hökmünde göçürmek üçin Enter basyň -- ýa-da meýdany syçan bilen süýräp çykaryň, goýberenňizde
  göçürilýär. Esc ýa-da sag basyş göçürmän çykýar.
- **Sütün jemi** (redaktorda Alt+Ins, dik bloklar açyk bolsa): bellenen sütündäki sanlary goşýar we jemini buferiň içine
  goýýar.

## Syçan we esasy saýlaýyş

Linux-da hakykatda iki bufer bar:

- **bufer**, Göçürmek bilen doldurylýan we Goýmak bilen okalýan;
- **esasy saýlaýyş**, diňe tekst saýlanda doldurylýan we syçanyň orta düwmesi bilen goýulýan.

Navigator şol bir düzgüne eýerýär. Redaktorda, konsolda ýa-da girizme setirinde teksti süýräp saýlanyňyzda ol esasy
saýlaýyş bolýar, **orta basyş** bolsa esasy saýlaýyşy goýýar. **Goşa basyş** sözi saýlaýar.

Navigator syçany özi ulanýandygy üçin, ol işleýän wagty terminalyň öz syçan saýlaýşy elýeterli däl. Ony ýene-de ulanmak
üçin (teksti terminalyň edişi boýunça saýlamak ýa-da onuň sag basyş menýusyna ýetmek üçin) süýrýän ýa-da basýan wagtyňyz
**Shift basyp duruň**. Bu köp terminalda işleýär.

## Terminalyňyzyň öz goýmagy

Terminalyňyzyň öz goýmak düwmesi bar, adatça **Ctrl+Shift+V**, we menýusynda Paste elementi. Şol goýmagy terminalyň özi
edýär: ol iş stolyň buferini Navigator-a siz ýazan ýaly ýazýar. Ol Navigator-yň sazlamalaryna we bufer guralynyň gurlan
ýa-da gurlan däldigine garamazdan işleýär.

Şonuň üçin başga programmada göçürilen tekstiň goýulmagy gowy işläp biler, emma Navigator-dan *daşyna* göçürmek işlemeýär:
birinji ugur terminalyň işi, ikinjisi bolsa Navigator-yňkydyr.

## «Ulgam buferi» sazlamasy

**Parametrler > Konfigurasiýa > Ulgamy sazlamak > Ulgam buferi**

- **Açyk** (ilkibaşdaky): Göçürmek teksti iş stolyňyzyň buferine goýýar, şonuň üçin beýleki programmalar ony goýup biler,
  Goýmak bolsa iş stolyň buferini okaýar.
- **Öçük**: Navigator DOS Navigator-yň edişi ýaly öz hususy buferini saklaýar. Göçüren zatlaryňyzyň hiç biri Navigator-dan
  çykmaýar. Terminalyňyzyň öz goýmagy (Ctrl+Shift+V) iş stolyň buferinde näme bolsa şony ýene-de getirýär.

Navigator, bu nähili bellenen bolsa-da, iň soňky göçüren zadyňyzyň öz nusgasyny hemişe saklaýar.

## Terminal bellikleri

Käbir terminallar düwmeleri Navigator olary görmänkä özleri üçin saklaýar, we programmanyň buferi ulanmagyna rugsat
bermekleri boýunça tapawutlanýarlar.

| Terminal                                  | Özi üçin alýar                                | Navigator-a buferi ulanmaga rugsat berýär | Näme etmeli                              |
|-------------------------------------------|-----------------------------------------------|----------------------------------|------------------------------------------|
| **Ghostty**                               | Ctrl+Ins, Shift+Ins, Shift+PgUp/PgDn/Home/End | Göçürmek: hawa. Goýmak: ilki sizden soraýar | Düwmeleri baglanyşykdan aýyryň (aşakda)  |
| **xfce4-terminal, GNOME Terminal, Tilix** | Ctrl+Ins, Shift+Ins (üýtgedip bolmaýar)       | Ýok                              | Bufer guralyny guruň; Ctrl+C/X/V ulanyň  |
| **PyCharm we beýleki JetBrains terminallary** | –                                         | Ýok                              | Bufer guralyny guruň                     |

### Ghostty

Ghostty ilkibaşda öz saýlanyny göçürmek üçin **Ctrl+Ins**, esasy saýlaýşy goýmak üçin **Shift+Ins** ulanýar, şonuň üçin
şol düwmeler Navigator-a hiç haçan ýetmeýär. Ol ýene-de süýşürmek üçin Shift+PgUp, Shift+PgDn, Shift+Home we Shift+End
ulanýar, olar bolsa redaktora tekst bellemek üçin gerek. Şuny Ghostty-iň konfigurasiýa faýlyna goşuň we Ghostty-ni
täzeden başladyň (her penjiräni ýapyň; täze sahypa ýeterlik däl):

```
keybind = ctrl+insert=unbind
keybind = shift+insert=unbind
keybind = shift+page_up=unbind
keybind = shift+page_down=unbind
keybind = shift+home=unbind
keybind = shift+end=unbind
```

Ghostty-iň özünde Ctrl+Shift+C we Ctrl+Shift+V bilen ýene-de göçürip we goýup bilersiňiz.

Ghostty programma buferi *okamazdan* öň rugsat soraýar. Bufer guralyňyz gurlan bolmasa, Navigator siziň jogabyňyzy
garaşmaýar we öz soňky göçürmesini goýýar. Navigator-yň soramazdan buferi okamagy üçin şuny goşuň:

```
clipboard-read = allow
```

Ghostty-iň haýsy düwmeleri baglandygyny görmek üçin `ghostty +list-keybinds --default` işlediň.

### xfce4-terminal, GNOME Terminal, Tilix

Bu terminallaryň hemmesi bir kitaphanada (VTE) gurlan we **Ctrl+Ins** (göçürmek) bilen **Shift+Ins** (esasy saýlaýşy
goýmak) düwmelerini özleri işleýär. Bu düwmeleri yzyna bermek üçin sazlama ýok, şonuň üçin olaryň ýerine
**Ctrl+C / Ctrl+X / Ctrl+V** (ýa-da Ctrl+Alt+C / X / V) ulanyň.

Olar programmanyň buferi ulanmak haýyşlaryny hem äsgermezlik edýär, şonuň üçin Navigator-dan daşyna göçürmek üçin
**bufer guraly zerurdyr**.

**xfce4-terminal**-da ýene-de *Edit > Preferences > Advanced* açyp **Disable all menu access keys** we **Disable menu
shortcut key** açyň. Ýogsam terminal Navigator-yň ulanýan Alt+E, Alt+F, Alt+V, Alt+T, Alt+B, Alt+H we F10 düwmelerinde
öz menýularyny açýar. Bunuň buferiň bilen baglanyşygy ýok, emma indiki duşjak zadyňyzdyr.

### PyCharm we beýleki JetBrains IDE-leri

Içine gurlan terminal programmanyň buferi ulanmak haýyşlaryny äsgermezlik edýär, şonuň üçin bufer guralyny guruň. *Ulgam
buferi* öçük bolsa, Navigator-yň içinde göçürmek we goýmak gural bolmasa-da işleýär.

## Bufer guralsyz

Navigator bufer guraly gurlan bolmasa-da işleýär:

- **Navigator-yň içinde** göçürmek we goýmak işleýär. Iş stolyň buferini okap bolmanda, Navigator öz soňky göçürmesini
  goýýar. Bu ilkinji gezek bolanda, bufer guralyny gurmagy teklip edýän habar görkezilýär.
- Navigator-dan beýleki programmalara **daşyna göçürmek** diňe terminalyňyz haýyşy kabul edýän bolsa işleýär (Ghostty
  edýär; xfce4-terminal, GNOME Terminal we PyCharm etmeýär).
- Beýleki programmalardan **Navigator-yň içine goýmak** terminalyňyzyň öz goýmak düwmesi (Ctrl+Shift+V) bilen hemişe işleýär.

Kemçilik şol: şonda Navigator-yň Goýmagy, başga programmada soňra göçüren zadyňyzy däl-de, *Navigator-da iň soňky
göçüren zadyňyzy* goýup biler.

## Ssh arkaly uzakdaky serwerde

Navigator-y başga maşynda ssh arkaly işledeniňizde, Navigator *şol ýerde* işleýär, emma gerek bufer *siziň* kompýuteriňizde.
Serwerdäki bufer guraly öz-özi kömek edip bilmeýär: serweriň iş stoly ýok, şonuň üçin ol ýerdäki `xclip`-iň teksti
goýjak ýeri ýok. Boşlugy ýapmagyň üç ýoly bar we birden köpüsini ulanyp bilersiňiz.

**Navigator-yň içinde göçürmek we goýmak, nämäni sazlanyňyzdan garamazdan, hemişe işleýär.** Kompýuteriňizdäki buferi
elýeterli bolmadyk wagty Navigator öz soňky göçürmesini goýýar.

### Içine goýmak: terminalyňyzyň goýmak düwmesi

Terminalyňyzyň öz goýmagy (adatça **Ctrl+Shift+V** ýa-da onuň menýusy) ýerli buferiňizi ssh sessiýasyna ýazýar. Ol hiç
hili sazlama talap etmeýär we kompýuteriňizden tekst getirmegiň iň çalt ýoludyr, sebäbi ony getirmek üçin hiç zat yzyna
gitmeli däl. Navigator-yň öz goýmak düwmeleri diňe Navigator-yň içinde göçüren tekstiňiz üçin gerek.

### Daşyna göçürmek: terminalyňyz (OSC 52)

Navigator ýerli terminalyňyzdan göçürilen teksti OSC 52 atly terminal mümkinçiligi bilen buferiňiziň içine goýmagy
haýyş edýär. Haýyş ssh baglanyşygy boýunça beýleki çykyş ýaly gidýär, şonuň üçin serwerde hiç zat gerek däl. Ol işleýärmi
ýa-da ýok, **ýerli** terminalyňyza bagly:

| Terminal                                  | Daşyna göçürmek                                  |
|-------------------------------------------|--------------------------------------------------|
| Ghostty, WezTerm, foot                    | Işleýär                                          |
| kitty                                     | Işleýär (`clipboard_control` `write-clipboard` rugsat bermeli, ilkibaşda şeýle) |
| Alacritty                                 | Işleýär (`[terminal]` içindäki `osc52` `Disabled` bolmaly däl) |
| xfce4-terminal, GNOME Terminal, Tilix     | Goldanmaýar; X11 forwarding ulanyň (aşakda)      |
| PyCharm we beýleki JetBrains terminallary | Goldanmaýar                                      |

Terminalyňyzy Navigator-syz synag etmek üçin şuny serwerde işlediň we soň kompýuteriňizde goýuň:

```sh
printf '\e]52;c;%s\a' "$(printf hello | base64)"
```

`hello` gelse, Navigator-dan daşyna göçürmek hem işleýär. Gelmese, terminalyňyz OSC 52-ni äsgermezlik edýär.

OSC 52 buferi *okap* hem biler, emma köp terminal ret edýär ýa-da ilki sizden soraýar, şonuň üçin içine goýmak üçin
terminalyň goýmak düwmesini ulanyň.

### Iki ugur: X11 forwarding

Ssh X11 baglanyşyklaryny serwerden kompýuteriňize ibere bilýär. Şonda serwer iş stolyňyza barýan `DISPLAY` alýar we
serwerdäki Navigator-yň bufer guraly, terminalyňyz näme goldasa-da, göçürmek we goýmak üçin **siziň** buferiňize ýetýär.

Size gerek:

- **Kompýuteriňizde**: X serweri. Her X11 iş stolynda bar; Wayland-da XWayland işi ýerine ýetirýär we buferi Wayland
  programmalary bilen paýlaşýar.
- **Serwerde**: `xclip` (ýa-da `xsel`) we `xauth` (`sudo apt install xclip xauth`, ýa-da `sudo dnf install xclip
  xorg-x11-xauth`), we `/etc/ssh/sshd_config` içinde `X11Forwarding yes`, ony köp distributiw eýýäm bellär. Barlamak
  üçin `sudo sshd -T | grep -i x11forwarding`.

Soň **`-Y`** bilen birikiň:

```sh
ssh -Y user@server
```

Ilkinji gezek `/usr/bin/xauth: file /home/user/.Xauthority does not exist` habaryny görüp bilersiňiz. Ol zyýansyz:
`xauth` faýly döredýär we habar gaýdyp gelmeýär. Işleýändigini barlamak üçin:

```sh
echo $DISPLAY                            # something like localhost:10.0
echo hello | xclip -selection clipboard  # then paste on your computer
```

Navigator-y şol bir sessiýadan, *Ulgam buferi* açyk bilen başladyň. Şol serwere her birikeňizde X11-i yzyna iberdirmek
üçin kompýuteriňizdäki `~/.ssh/config` faýlyna şuny goşuň:

```
Host server
    ForwardX11 yes
    ForwardX11Trusted yes
```

Bilmeli zatlar:

- **Howpsuzlyk.** `-Y` serwere X sessiýaňyza ynanýar: ondaky programma ýa-da ol ýerdäki root eýesi birikip duran wagtyňyz
  düwme basyşlaryňyzy, ekranyňyzy we buferiňizi okap biler. Ony diňe ynanýan serwerleriňiz bilen ulanyň. Ýönekeý `-X`
  serweri çäklendirýär, emma çäklendirme `xclip`-iň buferiňizi okamagyny hem saklap biler, şonuň üçin goýmak işlemän biler.
- **Goýmak bir salym gijikýär.** Navigator-yň her goýmagy serwerde `xclip` başladýar, ol buferiňizi tor arkaly getirýär.
  Internet boýunça birnäçe ýüz millisekunt adaty. Terminalyňyzyň goýmak düwmesi bu aýlawy aradan aýyrýar. Getirmek 2
  sekuntdan köp wagt alsa, Navigator ýüz öwürýär we öz soňky göçürmesini goýýar.
- **Göçürme baglanyşygy kesilende ýitip biler.** `xclip` göçürilen teksti serwerden bermegi dowam etdirýär, şonuň üçin ony
  soňra gerek bolsa, çykmazdan öň kompýuteriňizde bir ýere goýuň.

### tmux ýa-da screen içinde

**tmux** içinde, tmux-yň OSC 52 göçürmek haýyşlaryny terminalyňyza geçirmegi üçin `~/.tmux.conf` faýlyna şuny goşuň:

```
set -g set-clipboard on
```

X11 forwarding tmux-da, tmux sessiýasy forwarding bilen ssh sessiýasyndan başladylan bolsa işleýär. Öň döredilen ýa-da
täze birikmeden täzeden birikdirilen sessiýa köne `DISPLAY`-ny saklaýar. Şol ýerde `export DISPLAY=...` täze baha bilen
işlediň, ýa-da Navigator-y täze tmux penjiresinde başladyň.

Terminal göçürýän wagty zir-zibil çap edýän bolsa, terminal ýoluny Navigator-y `NAVKIT_CLIPBOARD=off nav` bilen
başladyp öçürip bilersiňiz.

## Kynçylyklary çözmek

**Göçürmek hiç zat etmeýär ýa-da tekst beýleki programmalara gelmeýär.**
Bufer guraly gurlan däl we terminalyňyz Navigator-yň haýyşyny äsgermezlik edýär. `xclip` ýa-da `wl-clipboard` guruň
([Çalt başlamak](#çalt-başlamak) bölümine serediň).

**Goýmak, başga programmada ýaňy göçüren zadymy däl-de, köne teksti goýýar.**
Navigator iş stolyň buferini okap bilmedi we öz soňky göçürmesini ulandy. Bufer guralyny guruň. Ghostty-de
`clipboard-read = allow` hem belläp bilersiňiz. Şol wagta çenli terminalyňyzyň goýmak düwmesini (Ctrl+Shift+V) ulanyň.

**Shift+Ins Ctrl+V-den başga zady goýýar.**
Terminalyňyz Shift+Ins-i tutdy we buferiň ýerine *esasy saýlaýşy* (islendik ýerde iň soňky ýagtyldan tekst) goýdy.
Ghostty-de ony ýokarda görkezilişi ýaly baglanyşykdan aýyryň. xfce4-terminal we GNOME Terminal-da Ctrl+V ulanyň.

**Düwme hiç zat etmeýär.**
Terminalyňyz ýa-da iş stolyňyz şol düwmäni saklaýandyr. Navigator çeşmesiniň göçürmesinden hakykatda näme gelýändigini
görüp bilersiňiz:

```sh
./venv/bin/python tools/keyprobe.py
```

Düwmäni basyň. Hiç zat çap edilmese, terminal ony saklady. Çykmak üçin `q` iki gezek basyň. Ýokarda sanalan beýleki
düwmeleriň birini ulanyň, ýa-da öz düwmäňizi baglaň (indiki bölüm).

**Ssh arkaly göçürilen tekst kompýuterime hiç haçan gelmeýär.**
Serweriň iş stoly ýok we ýerli terminalyňyz OSC 52-ni äsgermezlik edýär. X11 forwarding (`ssh -Y`) ýa-da OSC 52-ni
goldaýan terminal ulanyň; [Ssh arkaly uzakdaky serwerde](#ssh-arkaly-uzakdaky-serwerde) bölümine serediň.

**Ssh arkaly goýmak bir salym alýar.**
X11 forwarding bilen her goýmak buferiňizi tor arkaly getirýär. Kompýuteriňizdäki tekst üçin terminalyňyzyň goýmak düwmesini
(Ctrl+Shift+V) ulanyň; oňa aýlaw gerek däl.

**Ol bir terminalda işleýär, beýlekisinde işlemeýär.**
Bu garaşylýar. Şol terminaly [Terminal bellikleri](#terminal-bellikleri) bölüminde barlaň.

## Düwmeleri üýtgetmek

Her düwme siziň üýtgetmegiňiz üçin: **Parametrler > Konfigurasiýa > Düwme baglamalary** ýa-da
`~/.config/navigator/keybindings.ini` içinde. Bir buýrugyň birnäçe düwmesi bolup biler, `,` nyşany bilen aýrylýar:

```ini
clipboard_cut = shift+delete, ctrl+x, ctrl+alt+x
clipboard_copy = ctrl+insert, ctrl+c, ctrl+alt+c
clipboard_paste = shift+insert, ctrl+v, ctrl+alt+v
```

Bir düwme şol bir ýerde diňe bir buýruga degişli bolup biler. Redaktorda Ctrl+C-ni başga zada bermek üçin, ilki ony
`clipboard_copy`-dan aýyryň.

Navigator faýly ilkinji başlanýanda ähli ilkibaşdaky bahalary bilen ýazýar we ol ýerde ýazylany saklaýar. Faýlyňyz
ilkibaşdaky bahalaryň üýtgemesinden köne bolsa, köne düwmeleriňizi saklaýar. Düwme baglamalary dialogynda buýrugy saýlaň
we täzelerini almak üçin **Deslapky** basyň.
