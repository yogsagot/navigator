# Kopjimi dhe ngjitja në Navigator

Kopjimi dhe ngjitja brenda një programi terminali është më pak i thjeshtë nga sa duket. Navigator nuk zotëron një
dritare, prandaj nuk mund të flasë drejtpërdrejt me kujtesën e desktopit tuaj siç bën një redaktues grafik. Ka dy
mënyra për ta arritur:

- **Një mjet i vogël kujtese** i instaluar në kompjuterin tuaj (`xclip` ose `xsel` në X11, `wl-clipboard` në
  Wayland). Navigator ia jep tekstin mjetit, dhe mjeti e vë në kujtesë. Kjo është mënyra e besueshme.
- **Terminali juaj.** Navigator mund t'i kërkojë terminalit ta vendosë tekstin në kujtesë, ose ta lexojë prej saj.
  Disa terminale e bëjnë, disa ju pyesin së pari, dhe disa e shpërfillin fare kërkesën.

Mbi të gjitha, terminalet i mbajnë disa taste për vete, kështu që një tast që kopjon në një terminal mund të mos
arrijë kurrë te Navigator në një tjetër. Ky udhëzues shpjegon çfarë funksionon ku, dhe si ta rregulloni që gjithçka
të punojë thjesht.

## Fillim i shpejtë

1. **Instaloni një mjet kujtese.** Zbuloni çfarë lloj seance desktopi po përdorni:

   ```sh
   echo $XDG_SESSION_TYPE
   ```

   Pastaj instaloni mjetin për të:

   | Seanca    | Debian, Ubuntu, Mint          | Fedora                         |
   |-----------|-------------------------------|--------------------------------|
   | `x11`     | `sudo apt install xclip`      | `sudo dnf install xclip`       |
   | `wayland` | `sudo apt install wl-clipboard` | `sudo dnf install wl-clipboard` |

   `xsel` punon po aq mirë sa `xclip`; ju duhet vetëm njëri prej tyre.

2. **Në redaktues, përdorni Ctrl+C, Ctrl+X dhe Ctrl+V.** Ato punojnë në çdo terminal të provuar deri tani.

3. **Nëse përdorni Ghostty**, shtoni këto rreshta te `~/.config/ghostty/config` (ose `config.ghostty`) dhe rinisni
   Ghostty:

   ```
   keybind = ctrl+insert=unbind
   keybind = shift+insert=unbind
   ```

Kaq u duhet shumicës së njerëzve. Pjesa tjetër e këtij udhëzuesi është detaji pas kësaj. Po e ekzekutoni Navigator
në një server nëpërmjet ssh? Shihni [Në një server të largët nëpërmjet ssh](#në-një-server-të-largët-nëpërmjet-ssh).

## Tastet

Tastet varen nga vendi ku ndodheni në Navigator.

### Në redaktues (F4)

| Për të                                     | Shtypni                             |
|--------------------------------------------|-------------------------------------|
| Kopjuar                                    | **Ctrl+C**, Ctrl+Ins ose Ctrl+Alt+C |
| Prerë                                      | **Ctrl+X**, Shift+Del ose Ctrl+Alt+X |
| Ngjitur                                    | **Ctrl+V**, Shift+Ins ose Ctrl+Alt+V |
| Fshirë bllokun e shënuar pa e kopjuar      | Ctrl+Del                            |

Të katërta gjenden edhe në krye të menysë **Redaktuesi** (në shiritin e menysë ndërsa një redaktues është aktiv).

Kopjimi dhe prerja punojnë mbi bllokun e shënuar. Për të shënuar një bllok, mbani Shift ndërsa lëvizni kursorin, ose
tërhiqni me miun.

Ka tre bashkësi tastesh sepse asnjë bashkësi e vetme nuk punon kudo:

- **Ctrl+Ins / Shift+Del / Shift+Ins** janë tastet origjinale të DOS Navigator. Disa terminale i mbajnë Ctrl+Ins dhe
  Shift+Ins për vete (shihni [Shënime për terminalet](#shënime-për-terminalet)).
- **Ctrl+C / Ctrl+X / Ctrl+V** janë tastet që përdor çdo program tjetër.
- **Ctrl+Alt+C / Ctrl+Alt+X / Ctrl+Alt+V** janë një bashkësi rezervë, në rast se terminali ose desktopi juaj merr
  dy të tjerat.

> **Vini nga DOS Navigator?** Redaktuesi i tij i përdorte Ctrl+C, Ctrl+X dhe Ctrl+V për Page Down, kursorin poshtë
> dhe ndërrimin e futjes/mbishkrimit (tastet e WordStar). Navigator i përdor ato për kujtesën. PgDn, Down dhe Ins
> ende i bëjnë ato punë. Tastet e tjera të WordStar (Ctrl+K…, Ctrl+Q…, Ctrl+E, Ctrl+S e kështu me radhë) nuk janë të lidhura as
> ato si parazgjedhje; ngarkoni `keybindings_wordstar.ini` nga Opsione > Konfigurimi > Tastet e shkurtra >
> Ngarko për t'i marrë përsëri, ose `keybindings_dn151.ini` për të marrë edhe Ctrl+C/X/V e DN.

### Në rreshtat e futjes të dialogjeve dhe në rreshtin e komandave

| Për të  | Shtypni                                                                                              |
|---------|------------------------------------------------------------------------------------------------------|
| Kopjuar | Ctrl+Ins: kopjon përzgjedhjen, ose gjithë rreshtin nëse nuk ka asnjë të përzgjedhur. Ctrl+C kopjon një përzgjedhje. |
| Prerë   | Shift+Del                                                                                            |
| Ngjitur | Shift+Ins ose Ctrl+V                                                                                 |

Për të përzgjedhur tekst në një rresht, mbani Shift dhe lëvizni kursorin, ose tërhiqni me miun.

Në rreshtin e komandave nën panele, **Ctrl+E dhe Ctrl+X shkojnë prapa dhe përpara nëpër historikun e komandave**,
kështu që Ctrl+X nuk pret aty.

### Në konsolë (Ctrl+O)

Përzgjidhni tekst duke tërhequr me miun, ose klikoni dy herë një fjalë. Pastaj:

| Për të  | Shtypni                                                                 |
|---------|-------------------------------------------------------------------------|
| Kopjuar | Ctrl+Ins, ose Ctrl+C kur nuk po ekzekutohet asnjë program               |
| Ngjitur | Tastin e ngjitjes të vetë terminalit tuaj (zakonisht Ctrl+Shift+V), ose një klikim me të mesmin |

Kur një program po ekzekutohet në konsolë, Ctrl+C shkon te ai program (zakonisht për ta ndaluar), siç do të prisni.
Teksti që ngjitni shkon gjithashtu te programi që ekzekutohet.

### Mënyra të tjera për të kopjuar

- **Kalkulatori**: butoni *Kopjo* (Classic) dhe *Kalkulatori > Kopjo* (çdo pamje) e vënë rezultatin në kujtesë.
- **Kapje ekrani** (Alt+Shift+Ins): lëvizni dhe ndryshoni madhësinë e zonës me shigjetat dhe Shift+shigjetat, pastaj
  shtypni Enter për të kopjuar atë pjesë të ekranit si tekst -- ose tërhiqeni zonën me miun, dhe kopjohet kur ta
  lëshoni. Esc ose një klikim i djathtë del pa kopjuar.
- **Shuma e kolonës** (Alt+Ins në redaktues, me blloqet vertikale të ndezura): mbledh numrat në kolonën e shënuar dhe
  e vë totalin në kujtesë.

## Miu dhe përzgjedhja parësore

Në Linux ka në fakt dy kujtesa:

- **kujtesa**, e mbushur nga Kopjimi dhe e lexuar nga Ngjitja;
- **përzgjedhja parësore**, e mbushur thjesht duke përzgjedhur tekst dhe e ngjitur me butonin e mesëm të miut.

Navigator ndjek të njëjtën konventë. Kur tërhiqni mbi tekst në redaktues, në konsolë ose në një rresht futjeje, ai
bëhet përzgjedhja parësore, dhe një **klikim me të mesmin** ngjit përzgjedhjen parësore. Një **klikim i dyfishtë**
përzgjedh një fjalë.

Meqë Navigator e përdor vetë miun, përzgjedhja e terminalit tuaj me mi është jashtë mundësive ndërsa Navigator
ekzekutohet. Për ta përdorur gjithsesi (për të përzgjedhur tekst në mënyrën e terminalit, ose për të arritur menynë e
tij me klikim të djathtë), **mbani Shift** ndërsa tërhiqni ose klikoni. Kjo punon në shumicën e terminaleve.

## Ngjitja e vetë terminalit tuaj

Terminali juaj ka tastin e vet të ngjitjes, zakonisht **Ctrl+Shift+V**, dhe një zë Paste në menynë e tij. Ajo ngjitje
bëhet nga terminali: ai e shtyp kujtesën e desktopit te Navigator sikur ta kishit shtypur ju. Punon çfarëdo cilësimesh
të ketë Navigator dhe pavarësisht nëse është instaluar një mjet kujtese.

Prandaj ngjitja e tekstit të kopjuar në një program tjetër mund të punojë mirë ndërsa kopjimi *jashtë* Navigator jo:
drejtimi i parë është puna e terminalit, i dyti puna e Navigator.

## Cilësimi «Kujtesa e sistemit»

**Opsione > Konfigurimi > Cilësimet e sistemit > Kujtesa e sistemit**

- **E ndezur** (parazgjedhja): Kopjimi e vë tekstin në kujtesën e desktopit tuaj, që programet e tjera ta ngjitin, dhe
  Ngjitja lexon kujtesën e desktopit.
- **E fikur**: Navigator mban një kujtesë private të vetën, siç bënte DOS Navigator. Asgjë nga ajo që kopjoni nuk
  del nga Navigator. Ngjitja e vetë terminalit tuaj (Ctrl+Shift+V) prapë sjell çfarëdo që mban kujtesa e desktopit.

Navigator mban gjithmonë kopjen e vet të gjësë së fundit që keni kopjuar, si ta keni caktuar këtë.

## Shënime për terminalet

Disa terminale i mbajnë tastet për vete para se Navigator t'i shohë ndonjëherë, dhe ndryshojnë në atë nëse e lënë një
program të përdorë kujtesën.

| Terminali                                 | Çfarë merr për vete                           | E lë Navigator të përdorë kujtesën | Çfarë të bëhet                            |
|-------------------------------------------|-----------------------------------------------|----------------------------------|------------------------------------------|
| **Ghostty**                               | Ctrl+Ins, Shift+Ins, Shift+PgUp/PgDn/Home/End | Kopjim: po. Ngjitje: ju pyet së pari | Hiqni lidhjen e tasteve (më poshtë)          |
| **xfce4-terminal, GNOME Terminal, Tilix** | Ctrl+Ins, Shift+Ins (nuk ndryshohen)          | Jo                               | Instaloni një mjet kujtese; përdorni Ctrl+C/X/V |
| **PyCharm dhe terminalet e tjera JetBrains** | –                                          | Jo                               | Instaloni një mjet kujtese                |

### Ghostty

Si parazgjedhje Ghostty përdor **Ctrl+Ins** për të kopjuar përzgjedhjen e vet dhe **Shift+Ins** për të ngjitur
përzgjedhjen parësore, kështu që ato taste nuk arrijnë kurrë te Navigator. Përdor edhe Shift+PgUp, Shift+PgDn,
Shift+Home dhe Shift+End për të rrëshqitur, gjë që redaktuesi e do për të shënuar tekst. Shtoni këtë te skedari i
konfigurimit të Ghostty dhe rinisni Ghostty (mbyllni çdo dritare; një skedë e re nuk mjafton):

```
keybind = ctrl+insert=unbind
keybind = shift+insert=unbind
keybind = shift+page_up=unbind
keybind = shift+page_down=unbind
keybind = shift+home=unbind
keybind = shift+end=unbind
```

Mund të kopjoni dhe ngjitni prapë brenda vetë Ghostty me Ctrl+Shift+C dhe Ctrl+Shift+V.

Ghostty kërkon leje para se një program të *lexojë* kujtesën. Nëse nuk keni të instaluar asnjë mjet kujtese,
Navigator nuk pret përgjigjen tuaj dhe ngjit kopjen e vet të fundit. Që Navigator të lexojë kujtesën pa pyetur,
shtoni:

```
clipboard-read = allow
```

Për të parë cilët taste i lidh Ghostty, ekzekutoni `ghostty +list-keybinds --default`.

### xfce4-terminal, GNOME Terminal, Tilix

Këto terminale janë ndërtuar të gjitha mbi të njëjtën bibliotekë (VTE), që i trajton vetë **Ctrl+Ins** (kopjim) dhe
**Shift+Ins** (ngjit përzgjedhjen parësore). Nuk ka asnjë cilësim për t'i kthyer këto taste, prandaj përdorni
**Ctrl+C / Ctrl+X / Ctrl+V** (ose Ctrl+Alt+C / X / V) në vend të tyre.

Ato i shpërfillin edhe kërkesat e një programi për të përdorur kujtesën, kështu që **kërkohet një mjet kujtese** për
kopjimin jashtë Navigator.

Në **xfce4-terminal**, hapni gjithashtu *Edit > Preferences > Advanced* dhe ndizni **Disable all menu access keys**
dhe **Disable menu shortcut key**. Përndryshe terminali i hap menytë e veta me Alt+E, Alt+F, Alt+V, Alt+T, Alt+B,
Alt+H dhe F10, që i përdor Navigator. Kjo nuk ka lidhje me kujtesën, por është gjëja tjetër që do të ndeshni.

### PyCharm dhe IDE-të e tjera JetBrains

Terminali i brendshëm i shpërfill kërkesat e një programi për të përdorur kujtesën, prandaj instaloni një mjet
kujtese. Me *Kujtesa e sistemit* të fikur, kopjimi dhe ngjitja brenda Navigator punojnë pa të.

## Pa një mjet kujtese

Navigator prapë punon pa një mjet kujtese të instaluar:

- Kopjimi dhe ngjitja **brenda Navigator** punojnë. Kur kujtesa e desktopit nuk mund të lexohet, Navigator ngjit
  kopjen e vet të fundit. Herën e parë që ndodh, një mesazh sugjeron instalimin e një mjeti kujtese.
- Kopjimi **jashtë Navigator** te programet e tjera punon vetëm nëse terminali juaj e pranon kërkesën (Ghostty po;
  xfce4-terminal, GNOME Terminal dhe PyCharm jo).
- Ngjitja **në Navigator** nga programet e tjera punon gjithmonë me tastin e ngjitjes të vetë terminalit tuaj
  (Ctrl+Shift+V).

Çështja është që Ngjitja e Navigator mund të ngjitë atë që *kopjuat së fundi në Navigator*, jo atë që keni kopjuar
në një program tjetër që atëherë.

## Në një server të largët nëpërmjet ssh

Kur ekzekutoni Navigator në një makinë tjetër nëpërmjet ssh, Navigator ekzekutohet *atje*, por kujtesa që ju duhet
është në kompjuterin *tuaj*. Një mjet kujtese në server nuk mund të ndihmojë vetë: serveri nuk ka desktop, kështu që
`xclip` atje nuk ka ku ta vërë tekstin. Ka tre mënyra për ta mbushur boshllëkun, dhe mund të përdorni më shumë se
një.

**Kopjimi dhe ngjitja brenda Navigator punojnë gjithmonë**, çfarëdo që të rregulloni. Kur kujtesa në kompjuterin tuaj
nuk arrihet, Navigator ngjit kopjen e vet të fundit.

### Ngjitja brenda: tasti i ngjitjes i terminalit tuaj

Ngjitja e vetë terminalit tuaj (zakonisht **Ctrl+Shift+V**, ose menyja e tij) e shtyp kujtesën tuaj vendore në seancën
ssh. Nuk kërkon asnjë rregullim dhe është mënyra më e shpejtë për të sjellë tekst nga kompjuteri juaj, meqë asgjë
nuk duhet të udhëtojë prapa për ta marrë. Tastet e ngjitjes të vetë Navigator duhen vetëm për tekstin që keni
kopjuar brenda Navigator.

### Kopjimi jashtë: terminali juaj (OSC 52)

Navigator i kërkon terminalit tuaj vendor ta vërë tekstin e kopjuar në kujtesën tuaj, me një veçori terminali që
quhet OSC 52. Kërkesa udhëton poshtë lidhjes ssh si çdo dalje tjetër, prandaj nuk kërkon asgjë në server. Nëse
punon varet nga terminali juaj **vendor**:

| Terminali                                 | Kopjimi jashtë                                   |
|-------------------------------------------|--------------------------------------------------|
| Ghostty, WezTerm, foot                    | Punon                                            |
| kitty                                     | Punon (`clipboard_control` duhet të lejojë `write-clipboard`, siç bën si parazgjedhje) |
| Alacritty                                 | Punon (`osc52` te `[terminal]` nuk duhet të jetë `Disabled`) |
| xfce4-terminal, GNOME Terminal, Tilix     | Nuk mbështetet; përdorni përcjelljen X11 (më poshtë) |
| PyCharm dhe terminalet e tjera JetBrains  | Nuk mbështetet                                   |

Për të provuar terminalin tuaj pa Navigator, ekzekutoni këtë në server dhe pastaj ngjitni në kompjuterin tuaj:

```sh
printf '\e]52;c;%s\a' "$(printf hello | base64)"
```

Nëse `hello` arrin, edhe kopjimi jashtë Navigator punon. Nëse jo, terminali juaj e shpërfill OSC 52.

OSC 52 mund të *lexojë* gjithashtu kujtesën, por shumica e terminaleve e refuzojnë ose ju pyesin së pari, prandaj
për ngjitjen brenda përdorni tastin e ngjitjes të terminalit.

### Të dyja drejtimet: përcjellja X11

ssh mund të bartë lidhje X11 nga serveri prapa te kompjuteri juaj. Atëherë serveri merr një `DISPLAY` që të çon te
desktopi juaj, dhe mjeti i kujtesës i Navigator në server arrin kujtesën **tuaj**, për kopjim dhe për ngjitje,
çfarëdo që mbështet terminali juaj.

Ju duhet:

- **Në kompjuterin tuaj**: një server X. Çdo desktop X11 e ka; në Wayland e bën punën XWayland, dhe e ndan kujtesën
  me programet Wayland.
- **Në server**: `xclip` (ose `xsel`) dhe `xauth` (`sudo apt install xclip xauth`, ose `sudo dnf install xclip
  xorg-x11-xauth`), dhe `X11Forwarding yes` te `/etc/ssh/sshd_config`, që shumica e shpërndarjeve e kanë caktuar
  tashmë. Kontrolloni me `sudo sshd -T | grep -i x11forwarding`.

Pastaj lidhuni me **`-Y`**:

```sh
ssh -Y user@server
```

Herën e parë mund të shihni `/usr/bin/xauth: file /home/user/.Xauthority does not exist`. Është e padëmshme:
`xauth` e krijon skedarin dhe mesazhi nuk kthehet. Për të kontrolluar që punon:

```sh
echo $DISPLAY                            # something like localhost:10.0
echo hello | xclip -selection clipboard  # then paste on your computer
```

Nisni Navigator nga e njëjta seancë, me *Kujtesa e sistemit* të ndezur. Për të përcjellë X11 sa herë lidheni me atë
server, shtoni këtë te `~/.ssh/config` në kompjuterin tuaj:

```
Host server
    ForwardX11 yes
    ForwardX11Trusted yes
```

Gjëra për t'u ditur:

- **Siguria.** `-Y` i beson serverit seancën tuaj X: një program në të, ose kushdo me root atje, mund të lexojë
  shtypjet tuaja të tasteve, ekranin dhe kujtesën tuaj gjatë lidhjes. Përdoreni vetëm me servera që u besoni. `-X`
  i thjeshtë e kufizon serverin, por kufizimi mund ta pengojë edhe `xclip` të lexojë kujtesën tuaj, prandaj ngjitja
  mund të mos punojë.
- **Ngjitja ka një vonesë të shkurtër.** Çdo ngjitje e Navigator nis `xclip` në server, që e merr kujtesën tuaj
  nëpër rrjet. Disa qindra milisekonda janë normale nëpër internet. Tasti i ngjitjes i terminalit tuaj e shmang
  udhëtimin vajtje-ardhje. Nëse marrja zgjat më shumë se 2 sekonda, Navigator heq dorë dhe ngjit kopjen e vet të
  fundit.
- **Një kopjim mund të zhduket kur shkëputeni.** `xclip` vazhdon të shërbejë tekstin e kopjuar nga serveri, prandaj
  ngjitni diku në kompjuterin tuaj para se të dilni nëse ju duhet më pas.

### Në tmux ose screen

Brenda **tmux**, lëreni tmux t'i kalojë kërkesat e kopjimit OSC 52 te terminali juaj duke shtuar këtë te
`~/.tmux.conf`:

```
set -g set-clipboard on
```

Përcjellja X11 punon në tmux për sa kohë seanca tmux është nisur nga një seancë ssh me përcjellje. Një seancë e
krijuar më herët, ose e lidhur sërish nga një lidhje e re, mban `DISPLAY` e vjetër. Ekzekutoni atje `export
DISPLAY=...` me vlerën e re, ose nisni Navigator në një dritare të re tmux.

Nëse një terminal printon rrëmujë kur kopjoni, mund ta fikni rrugën e terminalit duke nisur Navigator me
`NAVKIT_CLIPBOARD=off nav`.

## Zgjidhja e problemeve

**Kopjimi nuk bën asgjë, ose teksti nuk arrin te programet e tjera.**
Nuk është instaluar asnjë mjet kujtese, dhe terminali juaj e shpërfill kërkesën e Navigator. Instaloni `xclip` ose
`wl-clipboard` (shihni [Fillim i shpejtë](#fillim-i-shpejtë)).

**Ngjitja ngjit tekst të vjetër, jo atë që sapo kopjova në një program tjetër.**
Navigator nuk mundi ta lexonte kujtesën e desktopit dhe përdori kopjen e vet të fundit. Instaloni një mjet kujtese.
Në Ghostty mund të caktoni edhe `clipboard-read = allow`. Deri atëherë, përdorni tastin e ngjitjes të terminalit
(Ctrl+Shift+V).

**Shift+Ins ngjit diçka ndryshe nga Ctrl+V.**
Terminali juaj e kapi Shift+Ins dhe ngjiti *përzgjedhjen parësore* (tekstin e fundit që theksuat kudo) në vend të
kujtesës. Në Ghostty, hiqni lidhjen siç tregohet më sipër. Në xfce4-terminal dhe GNOME Terminal, përdorni Ctrl+V.

**Një tast nuk bën asgjë fare.**
Ka shumë gjasa që terminali ose desktopi juaj e mban atë tast. Nga një kopje e burimit të Navigator mund të shihni
çfarë arrin në fakt:

```sh
./venv/bin/python tools/keyprobe.py
```

Shtypni tastin. Nëse nuk printohet asgjë, terminali e mbajti. Shtypni `q` dy herë për të dalë. Përdorni një nga
tastet e tjera të listuara më sipër, ose lidhni tastin tuaj (seksioni tjetër).

**Nëpërmjet ssh, teksti i kopjuar nuk arrin kurrë te kompjuteri im.**
Serveri nuk ka desktop, dhe terminali juaj vendor e shpërfill OSC 52. Përdorni përcjelljen X11 (`ssh -Y`), ose një
terminal që mbështet OSC 52; shihni [Në një server të largët nëpërmjet ssh](#në-një-server-të-largët-nëpërmjet-ssh).

**Nëpërmjet ssh, ngjitja zgjat pak.**
Me përcjelljen X11, çdo ngjitje merr kujtesën tuaj nëpër rrjet. Përdorni tastin e ngjitjes të terminalit
(Ctrl+Shift+V) për tekstin nga kompjuteri juaj; nuk ka nevojë për udhëtimin vajtje-ardhje.

**Punon në një terminal dhe jo në tjetrin.**
Kjo pritet. Kontrolloni atë terminal te [Shënime për terminalet](#shënime-për-terminalet).

## Ndryshimi i tasteve

Çdo tast është i juaji për ta ndryshuar te **Opsione > Konfigurimi > Tastet e shkurtra**, ose te
`~/.config/navigator/keybindings.ini`. Një komandë mund të ketë disa taste, të ndara me presje:

```ini
clipboard_cut = shift+delete, ctrl+x, ctrl+alt+x
clipboard_copy = ctrl+insert, ctrl+c, ctrl+alt+c
clipboard_paste = shift+insert, ctrl+v, ctrl+alt+v
```

Një tast mund t'i përkasë vetëm një komande në të njëjtin vend. Që t'ia jepni Ctrl+C diçkaje tjetër në redaktues,
hiqeni më parë nga `clipboard_copy`.

Navigator e shkruan skedarin me të gjitha parazgjedhjet kur niset për herë të parë, dhe mban atë që është shkruar
aty. Nëse skedari juaj është më i vjetër se një ndryshim i parazgjedhjeve, ai i mban tastet tuaja të vjetra. Zgjidhni
komandën te dialogu Tastet e shkurtra dhe shtypni **Parazgjedhje** për të marrë të rejat.
