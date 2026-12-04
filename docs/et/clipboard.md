# Kopeerimine ja kleepimine Navigatoris

Kopeerimine ja kleepimine terminaliprogrammis pole nii lihtne, kui paistab. Navigatoril pole oma akent, seega ei saa
see töölaua lõikelauaga otse suhelda, nagu graafiline redaktor. Selle jõudmiseks on kaks võimalust:

- **Väike lõikelauatööriist**, mis on teie arvutisse paigaldatud (`xclip` või `xsel` X11-s, `wl-clipboard`
  Waylandis). Navigator annab teksti tööriistale ja tööriist paneb selle lõikelauale. See on usaldusväärne viis.
- **Teie terminal.** Navigator võib paluda terminalil panna tekst lõikelauale või see sealt tagasi lugeda. Mõni
  terminal teeb seda, mõni küsib enne teilt luba ja mõni ignoreerib palvet täiesti.

Lisaks hoiavad terminalid mõned klahvid enda jaoks, nii et klahv, mis ühes terminalis kopeerib, ei pruugi teises
Navigatorini jõuda. See juhend selgitab, mis kus töötab ja kuidas kõik seadistada, et see lihtsalt töötaks.

## Kiirstart

1. **Paigaldage lõikelauatööriist.** Selgitage välja, millist töölauaseanssi te kasutate:

   ```sh
   echo $XDG_SESSION_TYPE
   ```

   Seejärel paigaldage sellele sobiv tööriist:

   | Seanss    | Debian, Ubuntu, Mint          | Fedora                         |
   |-----------|-------------------------------|--------------------------------|
   | `x11`     | `sudo apt install xclip`      | `sudo dnf install xclip`       |
   | `wayland` | `sudo apt install wl-clipboard` | `sudo dnf install wl-clipboard` |

   `xsel` töötab sama hästi kui `xclip`; vaja on ainult ühte neist.

2. **Kasutage redaktoris Ctrl+C, Ctrl+X ja Ctrl+V.** Need töötavad igas seni katsetatud terminalis.

3. **Kui kasutate Ghosttyt**, lisage need read faili `~/.config/ghostty/config` (või `config.ghostty`) ja
   taaskäivitage Ghostty:

   ```
   keybind = ctrl+insert=unbind
   keybind = shift+insert=unbind
   ```

See on kõik, mida enamik inimesi vajab. Ülejäänud juhend on selle taga olev üksikasjalik teave. Kas käitate
Navigatorit serveris ssh kaudu? Vt [Kaugserveris ssh kaudu](#kaugserveris-ssh-kaudu).

## Klahvid

Klahvid sõltuvad sellest, kus Navigatoris te olete.

### Redaktoris (F4)

| Soov                                       | Vajutage                            |
|--------------------------------------------|-------------------------------------|
| Kopeerida                                  | **Ctrl+C**, Ctrl+Ins või Ctrl+Alt+C |
| Lõigata                                    | **Ctrl+X**, Shift+Del või Ctrl+Alt+X |
| Kleepida                                   | **Ctrl+V**, Shift+Ins või Ctrl+Alt+V |
| Kustutada märgitud plokk kopeerimata       | Ctrl+Del                            |

Kõik neli on ka menüü **Redaktor** ülaosas (menüüribal, kui redaktor on aktiivne).

Kopeerimine ja lõikamine toimivad märgitud plokil. Ploki märkimiseks hoidke kursorit liigutades all Shift-klahvi
või lohistage hiirega.

Klahvikomplekte on kolm, sest ükski komplekt ei tööta igal pool:

- **Ctrl+Ins / Shift+Del / Shift+Ins** on algse DOS Navigatori klahvid. Mõni terminal hoiab Ctrl+Ins ja Shift+Ins
  enda jaoks (vt [Terminalimärkmed](#terminalimärkmed)).
- **Ctrl+C / Ctrl+X / Ctrl+V** on klahvid, mida kasutavad kõik teised programmid.
- **Ctrl+Alt+C / Ctrl+Alt+X / Ctrl+Alt+V** on varukomplekt juhuks, kui teie terminal või töölaud võtab ülejäänud
  kaks.

> **Tulete DOS Navigatorist?** Selle redaktoris olid Ctrl+C, Ctrl+X ja Ctrl+V leheküljest alla, kursor alla ja
> sisestus-/ülekirjutusrežiimi lüliti (WordStari klahvid). Navigator kasutab neid hoopis lõikelaua jaoks. PgDn, Down
> ja Ins teevad neid töid ikka. Ka teised WordStari klahvid (Ctrl+K…, Ctrl+Q…, Ctrl+E, Ctrl+S jne) pole vaikimisi
> seotud; nende tagasi saamiseks laadige fail `keybindings_wordstar.ini` menüüst Valikud > Konfiguratsioon >
> Klahviseosed > Laadi või fail `keybindings_dn151.ini`, et saada tagasi ka DN-i Ctrl+C/X/V.

### Dialoogiakna sisestusridades ja käsureal

| Soov     | Vajutage                                                                                             |
|----------|------------------------------------------------------------------------------------------------------|
| Kopeerida | Ctrl+Ins: kopeerib valiku või kogu rea, kui midagi pole valitud. Ctrl+C kopeerib valiku.            |
| Lõigata  | Shift+Del                                                                                            |
| Kleepida | Shift+Ins või Ctrl+V                                                                                 |

Rea teksti valimiseks hoidke kursorit liigutades all Shift-klahvi või lohistage hiirega.

Paneelide all olevas käsureal **liiguvad Ctrl+E ja Ctrl+X käskude ajaloos tagasi ja edasi**, seega Ctrl+X seal ei
lõika.

### Konsoolis (Ctrl+O)

Valige tekst hiirega lohistades või tehke sõnal topeltklõps. Seejärel:

| Soov     | Vajutage                                                                     |
|----------|------------------------------------------------------------------------------|
| Kopeerida | Ctrl+Ins või Ctrl+C, kui ükski programm ei tööta                             |
| Kleepida | Teie terminali enda kleepimisklahv (tavaliselt Ctrl+Shift+V) või keskmine klõps |

Kui konsoolis töötab programm, läheb Ctrl+C sellele programmile (tavaliselt selle peatamiseks), nagu ootate.
Kleebitud tekst läheb samuti töötavale programmile.

### Muud kopeerimisviisid

- **Kalkulaator**: nupp *Kopeeri* (Classic) ja *Kalkulaator > Kopeeri* (kõik näod) panevad tulemuse lõikelauale.
- **Ekraanikopeerija** (Alt+Shift+Ins): liigutage ja suurendage ala nooltega ja Shift+nooltega, seejärel vajutage
  Enter, et see ekraaniosa tekstina kopeerida -- või lohistage ala hiirega välja ning see kopeeritakse, kui
  lasete lahti. Esc või parem klõps lahkub kopeerimata.
- **Veeru summa** (Alt+Ins redaktoris, kui vertikaalsed plokid on sees): liidab märgitud veeru arvud ja paneb
  kogusumma lõikelauale.

## Hiir ja esmane valik

Linuxis on tegelikult kaks lõikelauda:

- **lõikelaud**, mida täidab Kopeeri ja loeb Kleebi;
- **esmane valik**, mis täitub lihtsalt teksti valimisega ja mida kleebitakse hiire keskmise nupuga.

Navigator järgib sama tava. Kui lohistate üle teksti redaktoris, konsoolis või sisestusreas, saab see esmaseks
valikuks ja **keskmine klõps** kleebib esmase valiku. **Topeltklõps** valib sõna.

Kuna Navigator kasutab hiirt ise, pole teie terminali enda hiirevalik Navigatori töö ajal kättesaadav. Selle
ikkagi kasutamiseks (teksti valimiseks terminali moel või selle parema klõpsu menüü avamiseks) **hoidke all
Shift-klahvi**, kui lohistate või klõpsate. See töötab enamikus terminalides.

## Teie terminali enda kleepimine

Teie terminalil on oma kleepimisklahv, tavaliselt **Ctrl+Shift+V**, ja Kleebi-kirje menüüs. Selle kleepimise teeb
terminal: see trükib töölaua lõikelaua sisu Navigatorisse, nagu oleksite selle ise trükkinud. See töötab olenemata
Navigatori sätetest ja sellest, kas lõikelauatööriist on paigaldatud.

Seepärast võib teises programmis kopeeritud teksti kleepimine hästi töötada, kuigi Navigatorist *välja*
kopeerimine ei tööta: esimene suund on terminali, teine Navigatori ülesanne.

## Säte „Süsteemi lõikelaud“

**Valikud > Konfiguratsioon > Süsteemi seadistus > Süsteemi lõikelaud**

- **Sees** (vaikimisi): Kopeeri paneb teksti teie töölaua lõikelauale, nii et teised programmid saavad seda
  kleepida, ja Kleebi loeb töölaua lõikelauda.
- **Väljas**: Navigator peab oma privaatset lõikelauda, nagu DOS Navigator. Miski, mida kopeerite, ei lahku
  Navigatorist. Teie terminali enda kleepimine (Ctrl+Shift+V) toob endiselt sisse selle, mida töölaua lõikelaud
  hoiab.

Navigator hoiab alati oma koopiat viimasest kopeeritust, olenemata sellest, kuidas see on seatud.

## Terminalimärkmed

Mõned terminalid hoiavad klahve enda jaoks enne, kui Navigator neid üldse näeb, ja need erinevad selle poolest, kas
nad lasevad programmil lõikelauda kasutada.

| Terminal                                  | Võtab enda jaoks                              | Lubab Navigatoril lõikelauda kasutada | Mida teha                                 |
|-------------------------------------------|-----------------------------------------------|----------------------------------|------------------------------------------|
| **Ghostty**                               | Ctrl+Ins, Shift+Ins, Shift+PgUp/PgDn/Home/End | Kopeerimine: jah. Kleepimine: küsib enne luba | Eemaldage klahvide sidumine (allpool) |
| **xfce4-terminal, GNOME Terminal, Tilix** | Ctrl+Ins, Shift+Ins (ei saa muuta)            | Ei                               | Paigaldage lõikelauatööriist; kasutage Ctrl+C/X/V |
| **PyCharm ja teised JetBrainsi terminalid** | –                                           | Ei                               | Paigaldage lõikelauatööriist             |

### Ghostty

Vaikimisi kasutab Ghostty **Ctrl+Ins** oma valiku kopeerimiseks ja **Shift+Ins** esmase valiku kleepimiseks, nii et
need klahvid ei jõua kunagi Navigatorini. Samuti kasutab see kerimiseks Shift+PgUp, Shift+PgDn, Shift+Home ja
Shift+End, mida redaktor vajab teksti märkimiseks. Lisage see Ghostty seadistusfaili ja taaskäivitage Ghostty
(sulgege kõik aknad; uus kaart ei piisa):

```
keybind = ctrl+insert=unbind
keybind = shift+insert=unbind
keybind = shift+page_up=unbind
keybind = shift+page_down=unbind
keybind = shift+home=unbind
keybind = shift+end=unbind
```

Ghostty-s endas saate ikka kopeerida ja kleepida klahvidega Ctrl+Shift+C ja Ctrl+Shift+V.

Ghostty küsib luba enne, kui programm tohib lõikelauda *lugeda*. Kui lõikelauatööriista pole paigaldatud, ei oota
Navigator teie vastust ja kleebib selle asemel oma viimase koopia. Et lubada Navigatoril lõikelauda ilma küsimata
lugeda, lisage:

```
clipboard-read = allow
```

Et näha, milliseid klahve Ghostty seob, käivitage `ghostty +list-keybinds --default`.

### xfce4-terminal, GNOME Terminal, Tilix

Need terminalid on kõik ehitatud sama teegi (VTE) peale, mis käsitleb **Ctrl+Ins** (kopeerimine) ja **Shift+Ins**
(esmase valiku kleepimine) ise. Nende klahvide tagasiandmiseks pole sätet, seega kasutage selle asemel **Ctrl+C /
Ctrl+X / Ctrl+V** (või Ctrl+Alt+C / X / V).

Need ignoreerivad ka programmi palveid lõikelauda kasutada, seega Navigatorist välja kopeerimiseks **on
lõikelauatööriist nõutav**.

**xfce4-terminalis** avage lisaks *Edit > Preferences > Advanced* ja lülitage sisse **Disable all menu access
keys** ja **Disable menu shortcut key**. Muidu avab terminal oma menüüd klahvidega Alt+E, Alt+F, Alt+V, Alt+T,
Alt+B, Alt+H ja F10, mida Navigator kasutab. See pole lõikelauaga seotud, kuid on järgmine asi, mille otsa te
komistaksite.

### PyCharm ja teised JetBrainsi IDE-d

Sisseehitatud terminal ignoreerib programmi palveid lõikelauda kasutada, seega paigaldage lõikelauatööriist. Kui
*Süsteemi lõikelaud* on väljas, töötab kopeerimine ja kleepimine Navigatori sees ilma selleta.

## Ilma lõikelauatööriistata

Navigator töötab ka siis, kui lõikelauatööriista pole paigaldatud:

- Kopeerimine ja kleepimine **Navigatori sees** töötavad. Kui töölaua lõikelauda ei saa lugeda, kleebib Navigator
  oma viimase koopia. Esimesel korral soovitab teade paigaldada lõikelauatööriista.
- Kopeerimine **Navigatorist välja** teistesse programmidesse töötab ainult siis, kui teie terminal palve vastu
  võtab (Ghostty võtab; xfce4-terminal, GNOME Terminal ja PyCharm mitte).
- Kleepimine **Navigatorisse** teistest programmidest töötab alati teie terminali enda kleepimisklahviga
  (Ctrl+Shift+V).

Konks on selles, et Navigatori Kleebi võib siis kleepida selle, mida *te viimati Navigatoris kopeerisite*, mitte
seda, mida olete vahepeal teises programmis kopeerinud.

## Kaugserveris ssh kaudu

Kui käitate Navigatorit ssh kaudu teises masinas, töötab Navigator *seal*, kuid lõikelaud, mida soovite, on *teie*
arvutis. Serveris olev lõikelauatööriist ei saa üksi aidata: serveril pole töölauda, seega pole serveri `xclip`-il
kuhugi teksti panna. Lünga ületamiseks on kolm viisi ja võite kasutada rohkem kui ühte.

**Kopeerimine ja kleepimine Navigatori sees töötab alati**, olenemata sellest, mida seadistate. Kui teie arvuti
lõikelauda ei saa kätte, kleebib Navigator oma viimase koopia.

### Sisse kleepimine: teie terminali kleepimisklahv

Teie terminali enda kleepimine (tavaliselt **Ctrl+Shift+V** või selle menüü) trükib teie kohaliku lõikelaua ssh
seanssi. See ei vaja seadistamist ja on kiireim viis teie arvutist teksti sisse tuua, kuna midagi ei pea selle
järele tagasi liikuma. Navigatori enda Kleebi-klahve on vaja ainult Navigatoris kopeeritud teksti jaoks.

### Välja kopeerimine: teie terminal (OSC 52)

Navigator palub teie kohalikul terminalil panna kopeeritud tekst teie lõikelauale, kasutades terminali funktsiooni
nimega OSC 52. Palve liigub mööda ssh ühendust nagu iga muu väljund, seega ei vaja see serveris midagi. See, kas
see töötab, sõltub teie **kohalikust** terminalist:

| Terminal                                  | Välja kopeerimine                                |
|-------------------------------------------|--------------------------------------------------|
| Ghostty, WezTerm, foot                    | Töötab                                           |
| kitty                                     | Töötab (`clipboard_control` peab lubama `write-clipboard`, nagu vaikimisi lubab) |
| Alacritty                                 | Töötab (`osc52` jaotises `[terminal]` ei tohi olla `Disabled`) |
| xfce4-terminal, GNOME Terminal, Tilix     | Pole toetatud; kasutage X11 edastust (allpool)   |
| PyCharm ja teised JetBrainsi terminalid   | Pole toetatud                                    |

Terminali Navigatorita proovimiseks käivitage serveris see ja kleepige seejärel oma arvutis:

```sh
printf '\e]52;c;%s\a' "$(printf hello | base64)"
```

Kui `hello` jõuab kohale, töötab ka Navigatorist välja kopeerimine. Kui ei, ignoreerib teie terminal OSC 52.

OSC 52 võib lõikelauda ka *lugeda*, kuid enamik terminale keeldub või küsib enne luba, seega kasutage sisse
kleepimiseks terminali kleepimisklahvi.

### Mõlemat pidi: X11 edastus

ssh võib kanda X11 ühendusi serverist tagasi teie arvutisse. Server saab siis `DISPLAY`, mis viib teie töölauani,
ja Navigatori lõikelauatööriist serveris jõuab **teie** lõikelauani, nii kopeerimiseks kui kleepimiseks, olenemata
sellest, mida teie terminal toetab.

Vaja on:

- **Teie arvutis**: X-serverit. Igal X11 töölaual see on; Waylandis teeb selle töö ära XWayland ja jagab
  lõikelauda Waylandi programmidega.
- **Serveris**: `xclip` (või `xsel`) ja `xauth` (`sudo apt install xclip xauth` või `sudo dnf install xclip
  xorg-x11-xauth`) ning `X11Forwarding yes` failis `/etc/ssh/sshd_config`, mille enamik distributsioone juba
  seab. Kontrollige käsuga `sudo sshd -T | grep -i x11forwarding`.

Seejärel looge ühendus lülitiga **`-Y`**:

```sh
ssh -Y user@server
```

Esimesel korral võite näha teadet `/usr/bin/xauth: file /home/user/.Xauthority does not exist`. See on kahjutu:
`xauth` loob faili ja teade ei tule enam tagasi. Töötamise kontrollimiseks:

```sh
echo $DISPLAY                            # something like localhost:10.0
echo hello | xclip -selection clipboard  # then paste on your computer
```

Käivitage Navigator samast seansist, kui *Süsteemi lõikelaud* on sees. Et X11 edastada iga kord, kui selle
serveriga ühenduse loote, lisage see oma arvutis faili `~/.ssh/config`:

```
Host server
    ForwardX11 yes
    ForwardX11Trusted yes
```

Mida teada:

- **Turvalisus.** `-Y` usaldab serverit teie X-seansiga: seal olev programm või igaüks, kellel seal on root,
  saab ühenduse ajal lugeda teie klahvivajutusi, ekraani ja lõikelauda. Kasutage seda ainult serveritega, mida
  usaldate. Lihtne `-X` piirab serverit, kuid piirang võib takistada ka `xclip`-il teie lõikelauda lugemast, seega
  kleepimine ei pruugi töötada.
- **Kleepimisel on väike viivitus.** Iga Navigatori kleepimine käivitab serveris `xclip`-i, mis toob teie
  lõikelaua võrgu kaudu. Paarsada millisekundit on internetis normaalne. Teie terminali kleepimisklahv väldib seda
  edasi-tagasi sõitu. Kui toomine võtab kauem kui 2 sekundit, annab Navigator alla ja kleebib oma viimase koopia.
- **Kopeeritu võib ühenduse katkestamisel kaduda.** `xclip` jätkab kopeeritud teksti pakkumist serverist, seega
  kleepige see enne väljalogimist kuhugi oma arvutis, kui seda hiljem vaja läheb.

### tmuxis või screenis

**tmuxi** sees laske tmuxil OSC 52 kopeerimispalved teie terminalile edasi anda, lisades faili `~/.tmux.conf`:

```
set -g set-clipboard on
```

X11 edastus töötab tmuxis seni, kuni tmuxi seanss alustati ssh seansist, kus edastus oli sees. Varem loodud või
uuest ühendusest taasühendatud seanss hoiab vana `DISPLAY` väärtust. Käivitage seal `export DISPLAY=...` uue
väärtusega või käivitage Navigator uues tmuxi aknas.

Kui terminal trükib kopeerimisel kraami, võite terminalitee välja lülitada, käivitades Navigatori käsuga
`NAVKIT_CLIPBOARD=off nav`.

## Tõrkeotsing

**Kopeerimine ei tee midagi või tekst ei jõua teistesse programmidesse.**
Lõikelauatööriista pole paigaldatud ja teie terminal ignoreerib Navigatori palvet. Paigaldage `xclip` või
`wl-clipboard` (vt [Kiirstart](#kiirstart)).

**Kleepimine kleebib vana teksti, mitte seda, mille just teises programmis kopeerisin.**
Navigator ei saanud töölaua lõikelauda lugeda ja kasutas oma viimast koopiat. Paigaldage lõikelauatööriist.
Ghostty-s võite ka seada `clipboard-read = allow`. Seni kasutage terminali kleepimisklahvi (Ctrl+Shift+V).

**Shift+Ins kleebib midagi muud kui Ctrl+V.**
Teie terminal püüdis Shift+Ins kinni ja kleepis lõikelaua asemel *esmase valiku* (viimase teksti, mille kuskil
esile tõstsite). Ghostty-s eemaldage selle sidumine, nagu eespool näidatud. xfce4-terminalis ja GNOME Terminalis
kasutage Ctrl+V.

**Klahv ei tee üldse midagi.**
Teie terminal või töölaud hoiab seda klahvi tõenäoliselt endale. Navigatori lähtekoodi koopiast näete, mis tegelikult
kohale jõuab:

```sh
./venv/bin/python tools/keyprobe.py
```

Vajutage klahvi. Kui midagi ei trükita, jättis terminal selle endale. Väljumiseks vajutage kaks korda `q`. Kasutage
mõnda teist ülal loetletud klahvi või siduge oma (järgmine jaotis).

**Ssh kaudu ei jõua kopeeritud tekst minu arvutisse.**
Serveril pole töölauda ja teie kohalik terminal ignoreerib OSC 52. Kasutage X11 edastust (`ssh -Y`) või terminali,
mis toetab OSC 52; vt [Kaugserveris ssh kaudu](#kaugserveris-ssh-kaudu).

**Ssh kaudu võtab kleepimine natuke aega.**
X11 edastusega toob iga kleepimine teie lõikelaua võrgu kaudu. Kasutage oma arvutist pärit teksti jaoks terminali
kleepimisklahvi (Ctrl+Shift+V); see ei vaja edasi-tagasi sõitu.

**See töötab ühes terminalis, aga mitte teises.**
See on ootuspärane. Vaadake seda terminali jaotisest [Terminalimärkmed](#terminalimärkmed).

## Klahvide muutmine

Iga klahvi saate muuta menüüs **Valikud > Konfiguratsioon > Klahviseosed** või failis
`~/.config/navigator/keybindings.ini`. Käsul võib olla mitu klahvi, eraldatud komadega:

```ini
clipboard_cut = shift+delete, ctrl+x, ctrl+alt+x
clipboard_copy = ctrl+insert, ctrl+c, ctrl+alt+c
clipboard_paste = shift+insert, ctrl+v, ctrl+alt+v
```

Klahv saab samas kohas kuuluda ainult ühele käsule. Et anda Ctrl+C redaktoris millelegi muule, võtke see esmalt
käsult `clipboard_copy` ära.

Navigator kirjutab faili esimesel käivitamisel kõigi vaikeväärtustega ja hoiab selle, mis sinna on kirjutatud. Kui
teie fail on vanem kui vaikeväärtuste muudatus, jätab see teie vanad klahvid alles. Valige dialoogiaknas
Klahviseosed käsk ja vajutage nuppu **Vaikimisi**, et võtta uued.
