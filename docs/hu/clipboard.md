# Másolás és beillesztés a Navigatorban

A másolás és beillesztés egy terminálprogramban kevésbé egyszerű, mint amilyennek látszik. A Navigatornak nincs
saját ablaka, ezért nem tud közvetlenül az asztal vágólapjával beszélni, ahogyan egy grafikus szerkesztő. Kétféle
módon éri el:

- **Egy kis vágólapeszközzel**, amely telepítve van a számítógépén (X11 alatt `xclip` vagy `xsel`, Wayland alatt
  `wl-clipboard`). A Navigator átadja a szöveget az eszköznek, az pedig a vágólapra teszi. Ez a megbízható út.
- **A terminálján keresztül.** A Navigator megkérheti a terminált, hogy tegye a szöveget a vágólapra, vagy olvassa
  vissza onnan. Egyes terminálok ezt megteszik, mások előbb megkérdezik Önt, megint mások teljesen figyelmen kívül
  hagyják a kérést.

Ráadásul a terminálok egyes billentyűket maguknak tartanak meg, így egy billentyű, amely az egyik terminálban
másol, a másikban talán sosem jut el a Navigatorhoz. Ez az útmutató elmagyarázza, mi hol működik, és hogyan állítsa
be úgy, hogy minden egyszerűen működjön.

## Gyors kezdés

1. **Telepítsen egy vágólapeszközt.** Nézze meg, milyen asztali munkamenetet futtat:

   ```sh
   echo $XDG_SESSION_TYPE
   ```

   Majd telepítse hozzá az eszközt:

   | Munkamenet | Debian, Ubuntu, Mint          | Fedora                         |
   |-----------|-------------------------------|--------------------------------|
   | `x11`     | `sudo apt install xclip`      | `sudo dnf install xclip`       |
   | `wayland` | `sudo apt install wl-clipboard` | `sudo dnf install wl-clipboard` |

   Az `xsel` ugyanúgy működik, mint az `xclip`; csak az egyikre van szükség.

2. **A szerkesztőben használja a Ctrl+C, Ctrl+X és Ctrl+V billentyűket.** Eddig minden kipróbált terminálban
   működnek.

3. **Ha Ghosttyt használ**, adja hozzá ezeket a sorokat a `~/.config/ghostty/config` (vagy `config.ghostty`)
   fájlhoz, és indítsa újra a Ghosttyt:

   ```
   keybind = ctrl+insert=unbind
   keybind = shift+insert=unbind
   ```

A legtöbb felhasználónak ennyi elég. Az útmutató további része a mögötte álló részleteket írja le. Ssh-n keresztül
egy kiszolgálón futtatja a Navigatort? Lásd: [Távoli kiszolgálón ssh-n keresztül](#távoli-kiszolgálón-ssh-n-keresztül).

## Billentyűk

A billentyűk attól függnek, hol jár a Navigatorban.

### A szerkesztőben (F4)

| Művelet                                    | Billentyű                           |
|--------------------------------------------|-------------------------------------|
| Másolás                                    | **Ctrl+C**, Ctrl+Ins vagy Ctrl+Alt+C |
| Kivágás                                    | **Ctrl+X**, Shift+Del vagy Ctrl+Alt+X |
| Beillesztés                                | **Ctrl+V**, Shift+Ins vagy Ctrl+Alt+V |
| A kijelölt blokk törlése másolás nélkül    | Ctrl+Del                            |

Mind a négy megtalálható a **Szerkesztés** menü tetején is (a menüsoron, amíg egy szerkesztő aktív).

A Másolás és a Kivágás a kijelölt blokkon működik. Blokk kijelöléséhez tartsa lenyomva a Shift billentyűt a kurzor
mozgatása közben, vagy húzza az egeret.

Azért van három billentyűkészlet, mert egyetlen készlet sem működik mindenhol:

- A **Ctrl+Ins / Shift+Del / Shift+Ins** az eredeti DOS Navigator billentyűi. Egyes terminálok a Ctrl+Ins és a
  Shift+Ins billentyűt maguknak tartják meg (lásd: [Megjegyzések a terminálokról](#megjegyzések-a-terminálokról)).
- A **Ctrl+C / Ctrl+X / Ctrl+V** az a billentyűkészlet, amelyet minden más program használ.
- A **Ctrl+Alt+C / Ctrl+Alt+X / Ctrl+Alt+V** tartalékkészlet arra az esetre, ha a terminál vagy az asztal elvenné
  a másik kettőt.

> **A DOS Navigatorból érkezik?** Annak szerkesztője a Ctrl+C, Ctrl+X és Ctrl+V billentyűt a Page Down, a kurzor
> lefelé és a beszúrás/felülírás váltás céljára használta (WordStar-billentyűk). A Navigator ehelyett a vágólapra
> használja őket. A PgDn, a Down és az Ins továbbra is ellátja ezeket a feladatokat. A többi WordStar-billentyű
> (Ctrl+K…, Ctrl+Q…, Ctrl+E, Ctrl+S és így tovább) alapértelmezés szerint szintén nincs hozzárendelve; a
> visszaállításukhoz töltse be a `keybindings_wordstar.ini` fájlt a
> *Beállítások > Konfiguráció > Billentyűkiosztás > Betöltés* segítségével, vagy a `keybindings_dn151.ini` fájlt, ha
> a DN Ctrl+C/X/V billentyűit is szeretné.

### A párbeszédablakok beviteli soraiban és a parancssorban

| Művelet     | Billentyű                                                                                            |
|-------------|------------------------------------------------------------------------------------------------------|
| Másolás     | Ctrl+Ins: a kijelölést másolja, vagy ha nincs kijelölés, az egész sort. A Ctrl+C a kijelölést másolja. |
| Kivágás     | Shift+Del                                                                                            |
| Beillesztés | Shift+Ins vagy Ctrl+V                                                                                |

Egy sorban a szöveg kijelöléséhez tartsa lenyomva a Shift billentyűt, és mozgassa a kurzort, vagy húzza az egeret.

A panelek alatti parancssorban **a Ctrl+E és a Ctrl+X a parancselőzményekben lép vissza és előre**, így ott a
Ctrl+X nem vág ki.

### A konzolban (Ctrl+O)

Jelölje ki a szöveget az egér húzásával, vagy kattintson duplán egy szóra. Ezután:

| Művelet     | Billentyű                                                                      |
|-------------|--------------------------------------------------------------------------------|
| Másolás     | Ctrl+Ins, vagy Ctrl+C, ha nem fut program                                      |
| Beillesztés | A terminál saját beillesztő billentyűje (általában Ctrl+Shift+V), vagy középső kattintás |

Ha a konzolban egy program fut, a Ctrl+C ahhoz a programhoz jut el (általában leállítja), ahogyan várható. A
beillesztett szöveg is a futó programhoz kerül.

### Más másolási lehetőségek

- **Számológép**: a *Másolás* gomb (Classic) és a *Számológép > Másolás* (minden nézetben) az eredményt a vágólapra
  teszi.
- **Képernyőkivágás** (Alt+Shift+Ins): a területet a nyilakkal és a Shift+nyilakkal mozgathatja és méretezheti,
  majd az Enter a képernyő azon részét szövegként másolja -- vagy húzza ki a területet az egérrel, és a gomb
  felengedésekor átmásolódik. Az Esc vagy egy jobb kattintás másolás nélkül lép ki.
- **Oszlopösszeg** (Alt+Ins a szerkesztőben, bekapcsolt függőleges blokkokkal): összeadja a kijelölt oszlopban lévő
  számokat, és az összeget a vágólapra teszi.

## Az egér és az elsődleges kijelölés

Linuxon valójában két vágólap van:

- a **vágólap**, amelyet a Másolás tölt fel, és a Beillesztés olvas;
- az **elsődleges kijelölés**, amelyet már a szöveg kijelölése is feltölt, és a középső egérgomb illeszt be.

A Navigator ugyanezt a szokást követi. Amikor a szerkesztőben, a konzolban vagy egy beviteli sorban szöveg fölött
húzza az egeret, az lesz az elsődleges kijelölés, és a **középső kattintás** az elsődleges kijelölést illeszti be. A
**dupla kattintás** egy szót jelöl ki.

Mivel a Navigator maga használja az egeret, a terminál saját egeres kijelölése nem érhető el, amíg a Navigator fut.
Ha mégis használná (hogy a terminál módján jelöljön ki szöveget, vagy elérje a jobb kattintásos menüjét), **tartsa
lenyomva a Shift billentyűt** húzás vagy kattintás közben. Ez a legtöbb terminálban működik.

## A terminál saját beillesztése

A terminálnak saját beillesztő billentyűje van, általában a **Ctrl+Shift+V**, és a menüjében egy Paste menüpont. Ezt
a beillesztést a terminál végzi: az asztal vágólapjának tartalmát úgy gépeli be a Navigatorba, mintha Ön gépelte
volna. A Navigator beállításaitól függetlenül működik, akár telepítve van vágólapeszköz, akár nincs.

Ezért fordulhat elő, hogy egy másik programban másolt szöveg beillesztése rendben működik, a Navigatorból *kifelé*
másolás viszont nem: az első irány a terminál dolga, a második a Navigatoré.

## A „Rendszervágólap” beállítás

**Beállítások > Konfiguráció > Rendszerbeállítás > Rendszervágólap**

- **Be** (az alapértelmezés): a Másolás az asztal vágólapjára teszi a szöveget, így más programok beilleszthetik,
  a Beillesztés pedig az asztal vágólapját olvassa.
- **Ki**: a Navigator saját, privát vágólapot tart fenn, ahogyan a DOS Navigator. Semmi sem hagyja el a Navigatort,
  amit másol. A terminál saját beillesztése (Ctrl+Shift+V) továbbra is behozza azt, ami az asztal vágólapján van.

A Navigator mindig megtartja a saját másolatát annak, amit legutóbb másolt, akárhogyan is van ez beállítva.

## Megjegyzések a terminálokról

Egyes terminálok bizonyos billentyűket maguknak tartanak meg, mielőtt a Navigator egyáltalán látná őket, és abban
is különböznek, hogy engedik-e egy programnak a vágólap használatát.

| Terminál                                  | Magának tartja meg                            | Engedi a Navigatornak a vágólapot | Teendő                                   |
|-------------------------------------------|-----------------------------------------------|----------------------------------|------------------------------------------|
| **Ghostty**                               | Ctrl+Ins, Shift+Ins, Shift+PgUp/PgDn/Home/End | Másolás: igen. Beillesztés: előbb rákérdez | A billentyűk hozzárendelésének törlése (lent) |
| **xfce4-terminal, GNOME Terminal, Tilix** | Ctrl+Ins, Shift+Ins (nem módosítható)         | Nem                              | Vágólapeszköz telepítése; Ctrl+C/X/V használata |
| **PyCharm és más JetBrains-terminálok**   | –                                             | Nem                              | Vágólapeszköz telepítése                 |

### Ghostty

A Ghostty alapértelmezés szerint a **Ctrl+Ins** billentyűvel a saját kijelölését másolja, a **Shift+Ins**
billentyűvel pedig az elsődleges kijelölést illeszti be, így ezek a billentyűk sosem jutnak el a Navigatorhoz. A
Shift+PgUp, Shift+PgDn, Shift+Home és Shift+End billentyűt is görgetésre használja, pedig a szerkesztőnek ezekre a
szöveg kijelöléséhez van szüksége. Adja hozzá ezt a Ghostty konfigurációs fájljához, és indítsa újra a Ghosttyt
(zárjon be minden ablakot; egy új lap nem elég):

```
keybind = ctrl+insert=unbind
keybind = shift+insert=unbind
keybind = shift+page_up=unbind
keybind = shift+page_down=unbind
keybind = shift+home=unbind
keybind = shift+end=unbind
```

Magában a Ghosttyban továbbra is másolhat és beilleszthet a Ctrl+Shift+C és a Ctrl+Shift+V billentyűvel.

A Ghostty engedélyt kér, mielőtt egy program *olvashatná* a vágólapot. Ha nincs telepítve vágólapeszköz, a
Navigator nem várja meg a válaszát, hanem a saját utolsó másolatát illeszti be. Ha azt szeretné, hogy a Navigator
kérdés nélkül olvashassa a vágólapot, adja hozzá ezt:

```
clipboard-read = allow
```

Hogy megnézze, mely billentyűket rendeli hozzá a Ghostty, futtassa a `ghostty +list-keybinds --default` parancsot.

### xfce4-terminal, GNOME Terminal, Tilix

Ezek a terminálok mind ugyanarra a könyvtárra (VTE) épülnek, amely maga kezeli a **Ctrl+Ins** (másolás) és a
**Shift+Ins** (az elsődleges kijelölés beillesztése) billentyűt. Nincs olyan beállítás, amellyel ezek a billentyűk
visszaadhatók, ezért helyettük használja a **Ctrl+C / Ctrl+X / Ctrl+V** (vagy a Ctrl+Alt+C / X / V) billentyűket.

A program vágólap-használati kéréseit is figyelmen kívül hagyják, ezért a Navigatorból kifelé másoláshoz **vágólapeszköz
szükséges**.

Az **xfce4-terminal** esetében nyissa meg az *Edit > Preferences > Advanced* lapot is, és kapcsolja be a **Disable
all menu access keys** és a **Disable menu shortcut key** beállítást. Különben a terminál az Alt+E, Alt+F, Alt+V,
Alt+T, Alt+B, Alt+H és F10 billentyűre a saját menüit nyitja meg, pedig ezeket a Navigator használja. Ennek nincs
köze a vágólaphoz, de ez a következő, amibe belefutna.

### PyCharm és más JetBrains IDE-k

A beépített terminál figyelmen kívül hagyja a program vágólap-használati kéréseit, ezért telepítsen
vágólapeszközt. Ha a *Rendszervágólap* ki van kapcsolva, a Navigatoron belüli másolás és beillesztés nélküle is
működik.

## Vágólapeszköz nélkül

A Navigator vágólapeszköz nélkül is működik:

- A másolás és beillesztés **a Navigatoron belül** működik. Ha az asztal vágólapja nem olvasható, a Navigator a saját
  utolsó másolatát illeszti be. Amikor ez először történik meg, egy üzenet javasolja egy vágólapeszköz telepítését.
- A **Navigatorból kifelé**, más programokba másolás csak akkor működik, ha a terminál elfogadja a kérést (a Ghostty
  igen; az xfce4-terminal, a GNOME Terminal és a PyCharm nem).
- Más programokból **a Navigatorba** beillesztés a terminál saját beillesztő billentyűjével (Ctrl+Shift+V) mindig
  működik.

A bökkenő az, hogy a Navigator Beillesztés parancsa ilyenkor azt illesztheti be, amit *legutóbb a Navigatorban
másolt*, nem azt, amit azóta egy másik programban másolt.

## Távoli kiszolgálón ssh-n keresztül

Ha a Navigatort ssh-n keresztül egy másik gépen futtatja, a Navigator *ott* fut, a kívánt vágólap viszont az *Ön*
számítógépén van. A kiszolgálón lévő vágólapeszköz önmagában nem segít: a kiszolgálón nincs asztal, így az ottani
`xclip` nem tudja hová tenni a szöveget. A rés háromféleképpen hidalható át, és egyszerre több is használható.

**A Navigatoron belüli másolás és beillesztés mindig működik**, bármit is állít be. Ha az Ön számítógépén lévő
vágólap nem érhető el, a Navigator a saját utolsó másolatát illeszti be.

### Beillesztés befelé: a terminál beillesztő billentyűje

A terminál saját beillesztése (általában **Ctrl+Shift+V**, vagy a menüje) a helyi vágólapot begépeli az
ssh-munkamenetbe. Nem igényel beállítást, és ez a leggyorsabb módja annak, hogy szöveget hozzon be a számítógépéről,
mivel semminek sem kell visszautaznia érte. A Navigator saját Beillesztés billentyűire csak a Navigatoron belül
másolt szöveghez van szükség.

### Másolás kifelé: a terminál (OSC 52)

A Navigator megkéri a helyi terminált, hogy tegye a másolt szöveget az Ön vágólapjára, egy OSC 52 nevű
terminálfunkció segítségével. A kérés az ssh-kapcsolaton ugyanúgy halad, mint bármely más kimenet, így a kiszolgálón
semmit sem igényel. Hogy működik-e, az a **helyi** termináltól függ:

| Terminál                                  | Másolás kifelé                                   |
|-------------------------------------------|--------------------------------------------------|
| Ghostty, WezTerm, foot                    | Működik                                          |
| kitty                                     | Működik (a `clipboard_control` beállításnak engedélyeznie kell a `write-clipboard` értéket, ahogyan alapértelmezés szerint teszi) |
| Alacritty                                 | Működik (a `[terminal]` szakasz `osc52` értéke nem lehet `Disabled`) |
| xfce4-terminal, GNOME Terminal, Tilix     | Nem támogatott; használjon X11-továbbítást (lent) |
| PyCharm és más JetBrains-terminálok       | Nem támogatott                                   |

Ha Navigator nélkül szeretné kipróbálni a terminálját, futtassa ezt a kiszolgálón, majd illessze be a
számítógépén:

```sh
printf '\e]52;c;%s\a' "$(printf hello | base64)"
```

Ha a `hello` megérkezik, a Navigatorból kifelé másolás is működik. Ha nem, a terminál figyelmen kívül hagyja az
OSC 52-t.

Az OSC 52 a vágólap *olvasására* is képes, de a legtöbb terminál ezt elutasítja, vagy előbb rákérdez, ezért a
befelé beillesztéshez a terminál beillesztő billentyűjét használja.

### Mindkét irányban: X11-továbbítás

Az ssh képes X11-kapcsolatokat továbbítani a kiszolgálóról vissza az Ön számítógépére. A kiszolgáló ekkor olyan
`DISPLAY` értéket kap, amely az Ön asztalához vezet, és a Navigator vágólapeszköze a kiszolgálón az **Ön**
vágólapját éri el, másoláshoz és beillesztéshez egyaránt, függetlenül attól, mit támogat a terminál.

Ehhez a következők kellenek:

- **Az Ön számítógépén**: egy X-kiszolgáló. Minden X11-asztalon van ilyen; Waylandon az XWayland látja el ezt a
  feladatot, és megosztja a vágólapot a Wayland-programokkal.
- **A kiszolgálón**: `xclip` (vagy `xsel`) és `xauth` (`sudo apt install xclip xauth` vagy `sudo dnf install xclip
  xorg-x11-xauth`), valamint `X11Forwarding yes` az `/etc/ssh/sshd_config` fájlban, amit a legtöbb disztribúció már
  beállít. Ellenőrizze ezzel: `sudo sshd -T | grep -i x11forwarding`.

Ezután a **`-Y`** kapcsolóval csatlakozzon:

```sh
ssh -Y user@server
```

Első alkalommal megjelenhet a `/usr/bin/xauth: file /home/user/.Xauthority does not exist` üzenet. Ez ártalmatlan:
az `xauth` létrehozza a fájlt, és az üzenet többé nem jelenik meg. A működés ellenőrzése:

```sh
echo $DISPLAY                            # something like localhost:10.0
echo hello | xclip -selection clipboard  # then paste on your computer
```

Ugyanebből a munkamenetből indítsa a Navigatort, bekapcsolt *Rendszervágólap* beállítással. Ha minden
csatlakozáskor továbbítani szeretné az X11-et arra a kiszolgálóra, adja hozzá ezt a számítógépén a `~/.ssh/config`
fájlhoz:

```
Host server
    ForwardX11 yes
    ForwardX11Trusted yes
```

Tudnivalók:

- **Biztonság.** A `-Y` megbízik a kiszolgálóban az Ön X-munkamenetét illetően: egy ott futó program, vagy bárki,
  akinek ott root jogosultsága van, olvashatja a billentyűleütéseit, a képernyőjét és a vágólapját, amíg csatlakozva
  van. Csak megbízható kiszolgálókkal használja. Az egyszerű `-X` korlátozza a kiszolgálót, de a korlátozás azt is
  megakadályozhatja, hogy az `xclip` olvassa az Ön vágólapját, így a beillesztés esetleg nem működik.
- **A beillesztésnek rövid késleltetése van.** Minden Navigator-beillesztés elindítja az `xclip`-et a kiszolgálón,
  amely a hálózaton át lekéri az Ön vágólapját. Interneten keresztül néhány száz ezredmásodperc szokásos. A terminál
  beillesztő billentyűje elkerüli ezt az oda-vissza utat. Ha a lekérés 2 másodpercnél tovább tart, a Navigator
  feladja, és a saját utolsó másolatát illeszti be.
- **Egy másolat eltűnhet, amikor bontja a kapcsolatot.** Az `xclip` a kiszolgálóról szolgálja ki a másolt szöveget,
  ezért ha később szüksége lesz rá, kijelentkezés előtt illessze be valahová a számítógépén.

### tmuxban vagy screenben

A **tmuxban** engedje meg, hogy a tmux továbbadja az OSC 52 másolási kéréseket a terminálnak; ehhez adja hozzá ezt
a `~/.tmux.conf` fájlhoz:

```
set -g set-clipboard on
```

Az X11-továbbítás tmuxban is működik, ha a tmux-munkamenetet továbbítással rendelkező ssh-munkamenetből indították.
A korábban létrehozott, vagy egy új kapcsolatból újra csatolt munkamenet a régi `DISPLAY` értéket tartja meg. Ott
futtassa az `export DISPLAY=...` parancsot az új értékkel, vagy indítsa a Navigatort egy új tmux-ablakban.

Ha egy terminál másoláskor értelmetlen karaktereket ír ki, a terminálon át vezető utat kikapcsolhatja, ha a
Navigatort `NAVKIT_CLIPBOARD=off nav` paranccsal indítja.

## Hibaelhárítás

**A Másolás nem csinál semmit, vagy a szöveg nem érkezik meg más programokba.**
Nincs telepítve vágólapeszköz, és a terminál figyelmen kívül hagyja a Navigator kérését. Telepítse az `xclip` vagy a
`wl-clipboard` csomagot (lásd: [Gyors kezdés](#gyors-kezdés)).

**A Beillesztés régi szöveget illeszt be, nem azt, amit éppen egy másik programban másoltam.**
A Navigator nem tudta olvasni az asztal vágólapját, és a saját utolsó másolatát használta. Telepítsen
vágólapeszközt. Ghosttyban a `clipboard-read = allow` is beállítható. Addig használja a terminál beillesztő
billentyűjét (Ctrl+Shift+V).

**A Shift+Ins mást illeszt be, mint a Ctrl+V.**
A terminál elkapta a Shift+Ins billentyűt, és a vágólap helyett az *elsődleges kijelölést* (a bárhol legutóbb
kijelölt szöveget) illesztette be. Ghosttyban törölje a hozzárendelését a fent látható módon. Az xfce4-terminalban
és a GNOME Terminalban használja a Ctrl+V billentyűt.

**Egy billentyű egyáltalán nem csinál semmit.**
Valószínűleg a terminál vagy az asztal tartja meg azt a billentyűt. A Navigator egy forráskód-példányából
megnézheti, mi érkezik meg valójában:

```sh
./venv/bin/python tools/keyprobe.py
```

Nyomja meg a billentyűt. Ha semmi sem jelenik meg, a terminál megtartotta. A kilépéshez nyomja meg kétszer a `q`
billentyűt. Használja a fent felsorolt billentyűk egy másikát, vagy rendeljen hozzá sajátot (következő szakasz).

**Ssh-n keresztül a másolt szöveg sosem érkezik meg a számítógépemre.**
A kiszolgálón nincs asztal, és a helyi terminál figyelmen kívül hagyja az OSC 52-t. Használjon X11-továbbítást
(`ssh -Y`), vagy olyan terminált, amely támogatja az OSC 52-t; lásd: [Távoli kiszolgálón ssh-n
keresztül](#távoli-kiszolgálón-ssh-n-keresztül).

**Ssh-n keresztül a beillesztés eltart egy ideig.**
X11-továbbítással minden beillesztés a hálózaton át kéri le az Ön vágólapját. A számítógépéről származó szöveghez
használja a terminál beillesztő billentyűjét (Ctrl+Shift+V); annak nincs szüksége az oda-vissza útra.

**Az egyik terminálban működik, a másikban nem.**
Ez várható. Nézze meg az adott terminált a [Megjegyzések a terminálokról](#megjegyzések-a-terminálokról) szakaszban.

## A billentyűk módosítása

Minden billentyűt módosíthat a **Beállítások > Konfiguráció > Billentyűkiosztás** párbeszédablakban, vagy a
`~/.config/navigator/keybindings.ini` fájlban. Egy parancsnak több billentyűje is lehet, vesszővel elválasztva:

```ini
clipboard_cut = shift+delete, ctrl+x, ctrl+alt+x
clipboard_copy = ctrl+insert, ctrl+c, ctrl+alt+c
clipboard_paste = shift+insert, ctrl+v, ctrl+alt+v
```

Ugyanazon a helyen egy billentyű csak egy parancshoz tartozhat. Ha a szerkesztőben a Ctrl+C billentyűt valami
másnak szeretné adni, előbb vegye el a `clipboard_copy` parancstól.

A Navigator az első indításkor minden alapértékével megírja a fájlt, és megtartja, ami benne áll. Ha a fájlja régebbi
az alapértékek egy változásánál, a régi billentyűit tartja meg. Az újakhoz válassza ki a parancsot a
Billentyűkiosztás párbeszédablakban, és nyomja meg az **Alapért.** gombot.
