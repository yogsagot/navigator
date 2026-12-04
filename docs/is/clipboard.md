# Afrita og líma í Navigator

Að afrita og líma innan útstöðvarforrits er ekki eins einfalt og það lítur út fyrir. Navigator á ekki glugga, svo
það getur ekki talað beint við klippiborð skjáborðsins eins og myndrænn ritill. Það hefur tvær leiðir til að ná til
þess:

- **Lítið klippiborðstól** sem er sett upp í tölvunni þinni (`xclip` eða `xsel` á X11, `wl-clipboard` á Wayland).
  Navigator réttir tólinu textann og tólið setur hann á klippiborðið. Þetta er áreiðanlega leiðin.
- **Útstöðin þín.** Navigator getur beðið útstöðina að setja texta á klippiborðið eða að lesa hann til baka. Sumar
  útstöðvar gera þetta, sumar spyrja þig fyrst og sumar hunsa beiðnina alveg.

Að auki taka útstöðvar suma lykla fyrir sig, svo lykill sem afritar í einni útstöð kemst kannski aldrei til Navigator
í annarri. Þessi leiðbeining útskýrir hvað virkar hvar og hvernig á að setja þetta upp svo að allt virki bara.

## Fljótleg byrjun

1. **Settu upp klippiborðstól.** Finndu út hvers konar skjáborðslotu þú ert með:

   ```sh
   echo $XDG_SESSION_TYPE
   ```

   Settu síðan upp tólið fyrir hana:

   | Lota      | Debian, Ubuntu, Mint          | Fedora                         |
   |-----------|-------------------------------|--------------------------------|
   | `x11`     | `sudo apt install xclip`      | `sudo dnf install xclip`       |
   | `wayland` | `sudo apt install wl-clipboard` | `sudo dnf install wl-clipboard` |

   `xsel` virkar eins vel og `xclip`; þú þarft aðeins annað þeirra.

2. **Notaðu Ctrl+C, Ctrl+X og Ctrl+V í ritlinum.** Þeir virka í öllum útstöðvum sem hafa verið prófaðar hingað til.

3. **Ef þú notar Ghostty**, bættu þessum línum við `~/.config/ghostty/config` (eða `config.ghostty`) og endurræstu
   Ghostty:

   ```
   keybind = ctrl+insert=unbind
   keybind = shift+insert=unbind
   ```

Þetta er allt sem flestir þurfa. Afgangur leiðbeiningarinnar eru smáatriðin á bak við þetta. Keyrir þú Navigator á
netþjóni yfir ssh? Sjá [Á fjarlægum netþjóni yfir ssh](#á-fjarlægum-netþjóni-yfir-ssh).

## Lyklar

Lyklarnir fara eftir því hvar þú ert í Navigator.

### Í ritlinum (F4)

| Til að                                     | Ýttu á                              |
|--------------------------------------------|-------------------------------------|
| Afrita                                     | **Ctrl+C**, Ctrl+Ins eða Ctrl+Alt+C |
| Klippa                                     | **Ctrl+X**, Shift+Del eða Ctrl+Alt+X |
| Líma                                       | **Ctrl+V**, Shift+Ins eða Ctrl+Alt+V |
| Eyða merktri blokk án þess að afrita hana  | Ctrl+Del                            |

Allar fjórar eru einnig efst í valmyndinni **Ritill** (á valmyndastikunni meðan ritill er virkur).

Afrita og Klippa verka á merktu blokkina. Til að merkja blokk skaltu halda inni Shift meðan þú færir bendilinn, eða
draga með músinni.

Lyklasettin eru þrjú því að ekkert eitt sett virkar alls staðar:

- **Ctrl+Ins / Shift+Del / Shift+Ins** eru upprunalegu lyklar DOS Navigator. Sumar útstöðvar taka Ctrl+Ins og
  Shift+Ins fyrir sig (sjá [Athugasemdir um útstöðvar](#athugasemdir-um-útstöðvar)).
- **Ctrl+C / Ctrl+X / Ctrl+V** eru lyklarnir sem öll önnur forrit nota.
- **Ctrl+Alt+C / Ctrl+Alt+X / Ctrl+Alt+V** eru varasett, ef útstöðin þín eða skjáborðið tekur hin tvö.

> **Kemurðu frá DOS Navigator?** Ritill þess notaði Ctrl+C, Ctrl+X og Ctrl+V fyrir síðu niður, bendil niður og
> víxlun milli innsetningar og yfirskriftar (WordStar-lyklar). Navigator notar þá í staðinn fyrir klippiborðið. PgDn,
> Down og Ins gera þessi verk áfram. Hinir WordStar-lyklarnir (Ctrl+K…, Ctrl+Q…, Ctrl+E, Ctrl+S og svo framvegis) eru
> heldur ekki bundnir sjálfgefið; hlaðaðu `keybindings_wordstar.ini` úr Valkostir > Uppsetning > Flýtilyklar > Hlaða
> til að fá þá aftur, eða `keybindings_dn151.ini` til að fá einnig Ctrl+C/X/V DN.

### Í innsláttarlínum glugga og á skipanalínunni

| Til að | Ýttu á                                                                                               |
|--------|------------------------------------------------------------------------------------------------------|
| Afrita | Ctrl+Ins: afritar valið, eða alla línuna ef ekkert er valið. Ctrl+C afritar val.                     |
| Klippa | Shift+Del                                                                                            |
| Líma   | Shift+Ins eða Ctrl+V                                                                                 |

Til að velja texta í línu skaltu halda inni Shift og færa bendilinn, eða draga með músinni.

Á skipanalínunni undir spjöldunum **fara Ctrl+E og Ctrl+X aftur á bak og áfram í skipanaferlinum**, svo Ctrl+X
klippir ekki þar.

### Í skipanaglugganum (Ctrl+O)

Veldu texta með því að draga með músinni, eða tvísmelltu á orð. Síðan:

| Til að | Ýttu á                                                                  |
|--------|-------------------------------------------------------------------------|
| Afrita | Ctrl+Ins, eða Ctrl+C þegar ekkert forrit er í gangi                     |
| Líma   | Límlykil útstöðvarinnar sjálfrar (venjulega Ctrl+Shift+V), eða miðjusmell |

Þegar forrit er í gangi í skipanaglugganum fer Ctrl+C til þess forrits (venjulega til að stöðva það), eins og
vænta má. Texti sem þú límir fer líka til forritsins sem er í gangi.

### Aðrar leiðir til að afrita

- **Reiknivél**: hnappurinn *Afrita* (Classic) og *Reiknivél > Afrita* (öll útlit) setja niðurstöðuna á klippiborðið.
- **Skjágrípari** (Alt+Shift+Ins): færðu og stækkaðu svæðið með örvunum og Shift+örvum, ýttu síðan á Enter til að
  afrita þann hluta skjásins sem texta -- eða dragðu svæðið út með músinni og það er afritað þegar þú sleppir. Esc
  eða hægri smellur hættir án þess að afrita.
- **Dálkasumma** (Alt+Ins í ritlinum, með lóðréttar blokkir á): leggur saman tölurnar í merkta dálkinum og setur
  heildina á klippiborðið.

## Músin og aðalvalið

Á Linux eru í raun tvö klippiborð:

- **klippiborðið**, sem Afrita fyllir og Líma les;
- **aðalvalið** (primary selection), sem fyllist bara við að velja texta og er límt með miðjuhnappi músarinnar.

Navigator fylgir sömu venju. Þegar þú dregur yfir texta í ritlinum, skipanaglugganum eða innsláttarlínu verður hann
að aðalvalinu, og **miðjusmellur** límir aðalvalið. **Tvísmellur** velur orð.

Þar sem Navigator notar músina sjálft er mússval útstöðvarinnar sjálfrar utan seilingar meðan Navigator er í gangi.
Til að nota það samt (til að velja texta á hátt útstöðvarinnar, eða til að ná í hægrismellsvalmynd hennar) skaltu
**halda inni Shift** meðan þú dregur eða smellir. Það virkar í flestum útstöðvum.

## Líming útstöðvarinnar sjálfrar

Útstöðin þín hefur sinn eigin límlykil, venjulega **Ctrl+Shift+V**, og atriðið Líma í valmynd sinni. Sú líming er
framkvæmd af útstöðinni: hún slær klippiborð skjáborðsins inn í Navigator eins og þú hefðir slegið það inn. Hún
virkar hvernig sem stillingar Navigator eru og hvort sem klippiborðstól er uppsett eða ekki.

Þess vegna getur verið að það virki vel að líma texta sem var afritaður í öðru forriti á meðan það virkar ekki að
afrita *út úr* Navigator: fyrri áttin er verk útstöðvarinnar, sú seinni verk Navigator.

## Stillingin „Klippiborð kerfis“

**Valkostir > Uppsetning > Kerfisstillingar > Klippiborð kerfis**

- **Kveikt** (sjálfgefið): Afrita setur texta á klippiborð skjáborðsins svo að önnur forrit geti límt hann, og Líma
  les klippiborð skjáborðsins.
- **Slökkt**: Navigator heldur sitt eigið einkaklippiborð, eins og DOS Navigator gerði. Ekkert sem þú afritar fer út
  úr Navigator. Líming útstöðvarinnar sjálfrar (Ctrl+Shift+V) kemur samt með það sem klippiborð skjáborðsins geymir.

Navigator geymir alltaf sitt eigið eintak af því sem þú afritaðir síðast, hvernig sem þetta er stillt.

## Athugasemdir um útstöðvar

Sumar útstöðvar taka lykla fyrir sig áður en Navigator sér þá nokkurn tímann, og þær eru ólíkar að því hvort þær
leyfa forriti að nota klippiborðið.

| Útstöð                                    | Tekur fyrir sig                               | Leyfir Navigator að nota klippiborðið | Hvað á að gera                          |
|-------------------------------------------|-----------------------------------------------|----------------------------------|------------------------------------------|
| **Ghostty**                               | Ctrl+Ins, Shift+Ins, Shift+PgUp/PgDn/Home/End | Afrita: já. Líma: spyr þig fyrst | Aftengdu lyklana (hér á eftir)           |
| **xfce4-terminal, GNOME Terminal, Tilix** | Ctrl+Ins, Shift+Ins (ekki hægt að breyta)     | Nei                              | Settu upp klippiborðstól; notaðu Ctrl+C/X/V |
| **PyCharm og aðrar JetBrains-útstöðvar**  | –                                             | Nei                              | Settu upp klippiborðstól                 |

### Ghostty

Sjálfgefið notar Ghostty **Ctrl+Ins** til að afrita sitt eigið val og **Shift+Ins** til að líma aðalvalið, svo þessir
lyklar komast aldrei til Navigator. Það notar líka Shift+PgUp, Shift+PgDn, Shift+Home og Shift+End til að fletta, en
ritillinn þarf þá til að merkja texta. Bættu þessu við stillingaskrá Ghostty og endurræstu Ghostty (lokaðu öllum
gluggum; nýr flipi nægir ekki):

```
keybind = ctrl+insert=unbind
keybind = shift+insert=unbind
keybind = shift+page_up=unbind
keybind = shift+page_down=unbind
keybind = shift+home=unbind
keybind = shift+end=unbind
```

Þú getur áfram afritað og límt í Ghostty sjálfu með Ctrl+Shift+C og Ctrl+Shift+V.

Ghostty biður um leyfi áður en forrit má *lesa* klippiborðið. Ef þú hefur ekkert klippiborðstól uppsett bíður
Navigator ekki eftir svari þínu heldur límir sitt eigið síðasta eintak. Til að leyfa Navigator að lesa klippiborðið án
þess að spyrja skaltu bæta við:

```
clipboard-read = allow
```

Til að sjá hvaða lyklum Ghostty er með bundna skaltu keyra `ghostty +list-keybinds --default`.

### xfce4-terminal, GNOME Terminal, Tilix

Þessar útstöðvar eru allar byggðar á sama safni (VTE), sem meðhöndlar sjálft **Ctrl+Ins** (afrita) og **Shift+Ins**
(líma aðalvalið). Engin stilling er til að gefa þessa lykla til baka, svo notaðu **Ctrl+C / Ctrl+X / Ctrl+V** (eða
Ctrl+Alt+C / X / V) í staðinn.

Þær hunsa líka beiðnir forrits um að nota klippiborðið, svo **klippiborðstól er nauðsynlegt** til að afrita út úr
Navigator.

Í **xfce4-terminal** skaltu einnig opna *Edit > Preferences > Advanced* og kveikja á **Disable all menu access keys**
og **Disable menu shortcut key**. Annars opnar útstöðin sínar eigin valmyndir á Alt+E, Alt+F, Alt+V, Alt+T, Alt+B,
Alt+H og F10, sem Navigator notar. Þetta tengist klippiborðinu ekki neitt, en það er næsta atriði sem þú myndir
rekast á.

### PyCharm og aðrar JetBrains-þróunarumhverfi

Innbyggða útstöðin hunsar beiðnir forrits um að nota klippiborðið, svo settu upp klippiborðstól. Með *Klippiborð
kerfis* slökkt virkar afritun og líming innan Navigator án þess.

## Án klippiborðstóls

Navigator virkar áfram án þess að klippiborðstól sé uppsett:

- Afrita og líma **innan Navigator** virkar. Þegar ekki er hægt að lesa klippiborð skjáborðsins límir Navigator sitt
  eigið síðasta eintak. Í fyrsta skipti sem þetta gerist stingur skilaboð upp á að setja upp klippiborðstól.
- Að afrita **út úr Navigator** í önnur forrit virkar aðeins ef útstöðin þín tekur við beiðninni (Ghostty gerir það;
  xfce4-terminal, GNOME Terminal og PyCharm gera það ekki).
- Að líma **inn í Navigator** úr öðrum forritum virkar alltaf með límlykli útstöðvarinnar sjálfrar (Ctrl+Shift+V).

Gallinn er sá að Líma í Navigator getur þá límt það sem *þú afritaðir síðast í Navigator*, ekki það sem þú afritaðir
í öðru forriti síðan.

## Á fjarlægum netþjóni yfir ssh

Þegar þú keyrir Navigator á annarri vél yfir ssh keyrir Navigator *þar*, en klippiborðið sem þú vilt er í *þinni*
tölvu. Klippiborðstól á netþjóninum getur ekki hjálpað eitt og sér: netþjónninn hefur ekkert skjáborð, svo `xclip`
þar hefur hvergi að setja textann. Þrjár leiðir eru til að brúa bilið og þú getur notað fleiri en eina.

**Að afrita og líma innan Navigator virkar alltaf**, hvað sem þú setur upp. Þegar ekki næst til klippiborðsins í
tölvunni þinni límir Navigator sitt eigið síðasta eintak.

### Að líma inn: límlykill útstöðvarinnar

Líming útstöðvarinnar sjálfrar (venjulega **Ctrl+Shift+V**, eða valmynd hennar) slær staðbundna klippiborðið þitt inn
í ssh-loturnar. Hún þarfnast engrar uppsetningar og er fljótlegasta leiðin til að koma texta inn úr tölvunni þinni,
þar sem ekkert þarf að ferðast til baka til að sækja hann. Límlyklar Navigator sjálfs eru aðeins nauðsynlegir fyrir
texta sem þú afritaðir innan Navigator.

### Að afrita út: útstöðin þín (OSC 52)

Navigator biður staðbundnu útstöðina þína að setja afritaðan texta á klippiborðið þitt, með útstöðvareiginleika sem
heitir OSC 52. Beiðnin ferðast niður ssh-tenginguna eins og hvert annað úttak, svo hún þarfnast einskis á
netþjóninum. Hvort þetta virkar fer eftir **staðbundinni** útstöð þinni:

| Útstöð                                    | Afrita út                                        |
|-------------------------------------------|--------------------------------------------------|
| Ghostty, WezTerm, foot                    | Virkar                                           |
| kitty                                     | Virkar (`clipboard_control` verður að leyfa `write-clipboard`, eins og sjálfgefið er) |
| Alacritty                                 | Virkar (`osc52` í `[terminal]` má ekki vera `Disabled`) |
| xfce4-terminal, GNOME Terminal, Tilix     | Ekki stutt; notaðu X11-áframsendingu (hér á eftir) |
| PyCharm og aðrar JetBrains-útstöðvar      | Ekki stutt                                       |

Til að prófa útstöðina þína án Navigator skaltu keyra þetta á netþjóninum og líma síðan í tölvunni þinni:

```sh
printf '\e]52;c;%s\a' "$(printf hello | base64)"
```

Ef `hello` berst virkar einnig að afrita út úr Navigator. Ef ekki hunsar útstöðin þín OSC 52.

OSC 52 getur líka *lesið* klippiborðið, en flestar útstöðvar neita eða spyrja þig fyrst, svo til að líma inn skaltu
nota límlykil útstöðvarinnar.

### Báðar leiðir: X11-áframsending

ssh getur flutt X11-tengingar frá netþjóninum aftur til tölvunnar þinnar. Netþjónninn fær þá `DISPLAY` sem leiðir að
skjáborðinu þínu, og klippiborðstól Navigator á netþjóninum nær til **þíns** klippiborðs, til að afrita og til að
líma, hvað sem útstöðin þín styður.

Þú þarft:

- **Í tölvunni þinni**: X-netþjón. Öll X11-skjáborð hafa einn; á Wayland sér XWayland um málið og deilir
  klippiborðinu með Wayland-forritum.
- **Á netþjóninum**: `xclip` (eða `xsel`) og `xauth` (`sudo apt install xclip xauth`, eða `sudo dnf install xclip
  xorg-x11-xauth`), og `X11Forwarding yes` í `/etc/ssh/sshd_config`, sem flestar dreifingar setja nú þegar.
  Athugaðu með `sudo sshd -T | grep -i x11forwarding`.

Tengstu síðan með **`-Y`**:

```sh
ssh -Y user@server
```

Í fyrsta skipti gætirðu séð `/usr/bin/xauth: file /home/user/.Xauthority does not exist`. Það er skaðlaust: `xauth`
býr til skrána og skilaboðin koma ekki aftur. Til að athuga að þetta virki:

```sh
echo $DISPLAY                            # something like localhost:10.0
echo hello | xclip -selection clipboard  # then paste on your computer
```

Ræstu Navigator úr sömu lotu, með *Klippiborð kerfis* kveikt. Til að áframsenda X11 í hvert skipti sem þú tengist
þeim netþjóni skaltu bæta þessu við `~/.ssh/config` í tölvunni þinni:

```
Host server
    ForwardX11 yes
    ForwardX11Trusted yes
```

Gott að vita:

- **Öryggi.** `-Y` treystir netþjóninum fyrir X-lotunni þinni: forrit á honum, eða hver sem hefur root-réttindi þar,
  getur lesið lyklaborðsinnslátt þinn, skjáinn þinn og klippiborðið þitt meðan þú ert tengd(ur). Notaðu það aðeins
  með netþjónum sem þú treystir. Venjulegt `-X` takmarkar netþjóninn, en takmörkunin getur líka komið í veg fyrir að
  `xclip` lesi klippiborðið þitt, svo líming gæti ekki virkað.
- **Líming tekur smástund.** Hver líming í Navigator ræsir `xclip` á netþjóninum, sem sækir klippiborðið þitt yfir
  netið. Nokkur hundruð millisekúndur eru eðlilegar yfir internetið. Límlykill útstöðvarinnar sparar ferðina fram og
  til baka. Ef sóknin tekur lengur en 2 sekúndur gefst Navigator upp og límir sitt eigið síðasta eintak.
- **Afrit getur horfið þegar þú aftengist.** `xclip` heldur áfram að bjóða fram afritaðan texta frá netþjóninum, svo
  límdu hann einhvers staðar í tölvunni þinni áður en þú skráir þig út ef þú þarft á honum að halda eftir á.

### Í tmux eða screen

Innan **tmux** skaltu láta tmux senda OSC 52 afritunarbeiðnirnar áfram til útstöðvarinnar með því að bæta þessu við
`~/.tmux.conf`:

```
set -g set-clipboard on
```

X11-áframsending virkar í tmux svo lengi sem tmux-lotan var ræst úr ssh-lotu með áframsendingu. Lota sem var búin til
fyrr, eða tengd aftur úr nýrri tengingu, heldur gamla `DISPLAY`. Keyrðu `export DISPLAY=...` með nýja gildinu þar,
eða ræstu Navigator í nýjum tmux-glugga.

Ef útstöð prentar rusl þegar þú afritar geturðu slökkt á útstöðvarleiðinni með því að ræsa Navigator með
`NAVKIT_CLIPBOARD=off nav`.

## Bilanaleit

**Afrita gerir ekkert, eða textinn berst ekki í önnur forrit.**
Ekkert klippiborðstól er uppsett og útstöðin þín hunsar beiðni Navigator. Settu upp `xclip` eða `wl-clipboard`
(sjá [Fljótleg byrjun](#fljótleg-byrjun)).

**Líma límir gamlan texta, ekki það sem ég var að afrita í öðru forriti.**
Navigator gat ekki lesið klippiborð skjáborðsins og notaði sitt eigið síðasta eintak. Settu upp klippiborðstól. Í
Ghostty geturðu líka stillt `clipboard-read = allow`. Þangað til skaltu nota límlykil útstöðvarinnar (Ctrl+Shift+V).

**Shift+Ins límir annað en Ctrl+V.**
Útstöðin þín greip Shift+Ins og límdi *aðalvalið* (síðasta texta sem þú merktir hvar sem er) í stað klippiborðsins. Í
Ghostty skaltu aftengja hann eins og sýnt er hér að ofan. Í xfce4-terminal og GNOME Terminal skaltu nota Ctrl+V.

**Lykill gerir alls ekkert.**
Útstöðin þín eða skjáborðið tekur líklega þann lykil fyrir sig. Úr frumkóðaútgáfu Navigator geturðu séð hvað
raunverulega berst:

```sh
./venv/bin/python tools/keyprobe.py
```

Ýttu á lykilinn. Ef ekkert er prentað hélt útstöðin honum. Ýttu tvisvar á `q` til að hætta. Notaðu annan af lyklunum
sem taldir eru upp hér að ofan, eða bindu þinn eigin (næsti kafli).

**Yfir ssh berst afritaður texti aldrei í tölvuna mína.**
Netþjónninn hefur ekkert skjáborð og staðbundna útstöðin þín hunsar OSC 52. Notaðu X11-áframsendingu (`ssh -Y`), eða
útstöð sem styður OSC 52; sjá [Á fjarlægum netþjóni yfir ssh](#á-fjarlægum-netþjóni-yfir-ssh).

**Yfir ssh tekur líming smástund.**
Með X11-áframsendingu sækir hver líming klippiborðið þitt yfir netið. Notaðu límlykil útstöðvarinnar (Ctrl+Shift+V)
fyrir texta úr tölvunni þinni; hann þarf ekki ferðina fram og til baka.

**Þetta virkar í einni útstöð en ekki í annarri.**
Það er viðbúið. Athugaðu þá útstöð í [Athugasemdum um útstöðvar](#athugasemdir-um-útstöðvar).

## Að breyta lyklunum

Þú getur breytt hverjum lykli í **Valkostir > Uppsetning > Flýtilyklar**, eða í `~/.config/navigator/keybindings.ini`.
Skipun getur haft nokkra lykla, aðgreinda með kommum:

```ini
clipboard_cut = shift+delete, ctrl+x, ctrl+alt+x
clipboard_copy = ctrl+insert, ctrl+c, ctrl+alt+c
clipboard_paste = shift+insert, ctrl+v, ctrl+alt+v
```

Lykill getur tilheyrt aðeins einni skipun á sama stað. Til að gefa einhverju öðru Ctrl+C í ritlinum skaltu taka hann
fyrst af `clipboard_copy`.

Navigator skrifar skrána með öllum sjálfgefnum gildum þegar það ræsist fyrst og heldur því sem þar er skrifað. Ef
skráin þín er eldri en breyting á sjálfgefnu gildunum heldur hún gömlu lyklunum þínum. Veldu skipunina í glugganum
Flýtilyklar og ýttu á **Sjálfgefið** til að taka nýju.
