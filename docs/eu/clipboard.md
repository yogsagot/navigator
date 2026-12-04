# Kopiatu eta itsatsi Navigator-en

Terminaleko programa baten barruan kopiatzea eta itsastea ez da ematen duen bezain erraza. Navigator-ek ez du leiho
propiorik, beraz ezin du zuzenean zure mahaigainaren arbelarekin hitz egin, editore grafiko batek egiten duen bezala.
Arbelera heltzeko bi bide ditu:

- **Arbel-tresna txiki bat**, zure ordenagailuan instalatua (`xclip` edo `xsel` X11-n, `wl-clipboard` Wayland-en).
  Navigator-ek testua tresnari ematen dio, eta tresnak arbelean jartzen du. Hau da bide fidagarria.
- **Zure terminala.** Navigator-ek terminalari eska diezaioke testua arbelean jartzeko edo arbeletik irakurtzeko.
  Terminal batzuek egiten dute, batzuek aurrez galdetzen dizute, eta batzuek eskaera erabat baztertzen dute.

Horrez gain, terminalek tekla batzuk beretzat gordetzen dituzte, beraz terminal batean kopiatzen duen tekla batek
agian ez du inoiz Navigator-era iristen beste batean. Gida honek zer dabilen non azaltzen du, eta dena berez
funtziona dezan nola konfiguratu.

## Hasiera azkarra

1. **Instalatu arbel-tresna bat.** Jakin zer motatako mahaigain-saioa erabiltzen ari zaren:

   ```sh
   echo $XDG_SESSION_TYPE
   ```

   Gero instalatu horren tresna:

   | Saioa     | Debian, Ubuntu, Mint          | Fedora                         |
   |-----------|-------------------------------|--------------------------------|
   | `x11`     | `sudo apt install xclip`      | `sudo dnf install xclip`       |
   | `wayland` | `sudo apt install wl-clipboard` | `sudo dnf install wl-clipboard` |

   `xsel` `xclip` bezain ondo dabil; bietako bat bakarrik behar duzu.

2. **Editorean, erabili Ctrl+C, Ctrl+X eta Ctrl+V.** Orain arte probatutako terminal guztietan dabiltza.

3. **Ghostty erabiltzen baduzu**, gehitu lerro hauek `~/.config/ghostty/config` fitxategian (edo `config.ghostty`
   fitxategian) eta berrabiarazi Ghostty:

   ```
   keybind = ctrl+insert=unbind
   keybind = shift+insert=unbind
   ```

Jende gehienak hori besterik ez du behar. Gidaren gainerakoa horren azpiko xehetasuna da. Navigator zerbitzari batean
ssh bidez exekutatzen duzu? Ikus [Urruneko zerbitzari batean ssh bidez](#urruneko-zerbitzari-batean-ssh-bidez).

## Teklak

Teklak Navigator-en non zauden araberakoak dira.

### Editorean (F4)

| Zertarako                                  | Sakatu                              |
|--------------------------------------------|-------------------------------------|
| Kopiatu                                    | **Ctrl+C**, Ctrl+Ins edo Ctrl+Alt+C |
| Ebaki                                      | **Ctrl+X**, Shift+Del edo Ctrl+Alt+X |
| Itsatsi                                    | **Ctrl+V**, Shift+Ins edo Ctrl+Alt+V |
| Markatutako blokea kopiatu gabe ezabatu    | Ctrl+Del                            |

Lau aukerak *Editorea* menuaren goialdean ere badaude (menu-barran, editore bat aktibo dagoenean).

Kopiatu eta Ebaki markatutako blokean egiten dute lan. Bloke bat markatzeko, eutsi Shift sakatuta kurtsorea mugitzen
duzun bitartean, edo arrastatu sagua.

Hiru tekla-multzo daude, ez dagoelako multzo bat toki guztietan dabilenik:

- **Ctrl+Ins / Shift+Del / Shift+Ins** DOS Navigator-en jatorrizko teklak dira. Terminal batzuek Ctrl+Ins eta
  Shift+Ins beretzat gordetzen dituzte (ikus [Terminalei buruzko oharrak](#terminalei-buruzko-oharrak)).
- **Ctrl+C / Ctrl+X / Ctrl+V** beste programa guztiek erabiltzen dituzten teklak dira.
- **Ctrl+Alt+C / Ctrl+Alt+X / Ctrl+Alt+V** ordezko multzo bat da, zure terminalak edo mahaigainak beste biak hartzen
  baditu.

> **DOS Navigator-etik zatoz?** Bere editoreak Ctrl+C, Ctrl+X eta Ctrl+V erabiltzen zituen orrialde-jaitsierarako,
> kurtsorea behera eramateko eta txertatu/gainidatzi txandakatzeko (WordStar teklak). Navigator-ek arbelerako
> erabiltzen ditu. PgDn, Down eta Ins tekletatik lan horiek egiten jarraitzen dute. Gainerako WordStar teklak (Ctrl+K…,
> Ctrl+Q…, Ctrl+E, Ctrl+S eta abar) ere ez daude lotuta berez; kargatu `keybindings_wordstar.ini` *Aukerak >
> Konfigurazioa > Laster-teklak > Kargatu* bidez itzultzeko, edo `keybindings_dn151.ini` DN-ren Ctrl+C/X/V ere
> lortzeko.

### Elkarrizketa-koadroetako sarrera-lerroetan eta komando-lerroan

| Zertarako | Sakatu                                                                                               |
|-----------|------------------------------------------------------------------------------------------------------|
| Kopiatu   | Ctrl+Ins: hautapena kopiatzen du, edo lerro osoa ezer hautatuta ez badago. Ctrl+C-k hautapen bat kopiatzen du. |
| Ebaki     | Shift+Del                                                                                            |
| Itsatsi   | Shift+Ins edo Ctrl+V                                                                                 |

Lerro batean testua hautatzeko, eutsi Shift sakatuta kurtsorea mugitzen duzun bitartean, edo arrastatu sagua.

Panelen azpiko komando-lerroan, **Ctrl+E eta Ctrl+X komandoen historian atzera eta aurrera dabiltza**, beraz Ctrl+X-k
ez du ebakitzen han.

### Kontsolan (Ctrl+O)

Hautatu testua sagua arrastatuz, edo egin klik bikoitza hitz batean. Gero:

| Zertarako | Sakatu                                                                          |
|-----------|---------------------------------------------------------------------------------|
| Kopiatu   | Ctrl+Ins, edo Ctrl+C programarik exekutatzen ari ez denean                      |
| Itsatsi   | Zure terminalaren itsasteko tekla propioa (normalean Ctrl+Shift+V), edo erdiko klika |

Kontsolan programa bat exekutatzen ari denean, Ctrl+C programa horri doa (normalean gelditzeko), espero daitekeen
bezala. Itsasten duzun testua ere exekutatzen ari den programari doa.

### Kopiatzeko beste modu batzuk

- **Kalkulagailua**: *Kopiatu* botoiak (Klasikoa) eta *Kalkulagailua > Kopiatu* aukerak (aurpegi guztietan) emaitza
  arbelean jartzen dute.
- **Pantaila-hartzailea** (Alt+Shift+Ins): mugitu eta neurtu eremua geziekin eta Shift+geziekin, eta sakatu Enter
  pantailaren zati hori testu gisa kopiatzeko; edo arrastatu eremua sagua erabiliz, eta askatzen duzunean kopiatzen da.
  Esc edo eskuineko klikak kopiatu gabe irteten dira.
- **Zutabe-batuketa** (Alt+Ins editorean, bloke bertikalak aktibatuta): markatutako zutabeko zenbakiak batzen ditu eta
  guztizkoa arbelean jartzen du.

## Sagua eta hautapen primarioa

Linux-en bi arbel daude, egiatan:

- **arbela**, Kopiatu aginduak betetzen duena eta Itsatsi aginduak irakurtzen duena;
- **hautapen primarioa**, testua hautatzearekin soilik betetzen dena eta saguaren erdiko botoiarekin itsasten dena.

Navigator-ek konbentzio bera jarraitzen du. Editorean, kontsolan edo sarrera-lerro batean testuaren gainean
arrastatzen duzunean, hautapen primario bihurtzen da, eta **erdiko klik** batek hautapen primarioa itsasten du.
**Klik bikoitz** batek hitz bat hautatzen du.

Navigator-ek berak erabiltzen duenez sagua, zure terminalaren sagu-hautapena ez dago eskura Navigator exekutatzen ari
den bitartean. Hala ere erabiltzeko (testua terminalaren erara hautatzeko edo eskuineko klikeko menura heltzeko),
**eutsi Shift sakatuta** arrastatzean edo klik egitean. Terminal gehienetan dabil.

## Zure terminalaren itsasteko modua

Zure terminalak itsasteko tekla propioa du, normalean **Ctrl+Shift+V**, eta Itsatsi elementu bat bere menuan. Itsasketa
hori terminalak berak egiten du: mahaigainaren arbela Navigator-en idazten du zuk idatziko bazenu bezala. Navigator-en
ezarpenak edozein direla ere eta arbel-tresnarik instalatuta egon edo ez, dabil.

Horregatik beste programa batean kopiatutako testua itsasteak ondo funtziona dezake, Navigator-etik *kanpora*
kopiatzeak ez bitartean: lehen norabidea terminalaren lana da, bigarrena Navigator-ena.

## «Sistemako arbela» ezarpena

**Aukerak > Konfigurazioa > Sistema > Sistemako arbela**

- **Aktibatuta** (lehenetsia): Kopiatu aginduak testua zure mahaigainaren arbelean jartzen du, beste programek itsats
  dezaten, eta Itsatsi aginduak mahaigainaren arbela irakurtzen du.
- **Desaktibatuta**: Navigator-ek arbel pribatu bat gordetzen du, DOS Navigator-ek bezala. Kopiatzen duzun ezerk ez du
  Navigator uzten. Zure terminalaren itsasteko moduak (Ctrl+Shift+V) mahaigainaren arbelak duena ekartzen jarraitzen
  du.

Navigator-ek beti gordetzen du kopiatu duzun azken gauzaren kopia propioa, ezarpena edozein dela ere.

## Terminalei buruzko oharrak

Terminal batzuek tekla batzuk beretzat gordetzen dituzte Navigator-ek ikusi aurretik, eta ezberdinak dira programa bati
arbela erabiltzen uzteko moduan.

| Terminala                                 | Beretzat hartzen du                           | Navigator-i arbela erabiltzen uzten dio | Zer egin                                 |
|-------------------------------------------|-----------------------------------------------|----------------------------------|------------------------------------------|
| **Ghostty**                               | Ctrl+Ins, Shift+Ins, Shift+PgUp/PgDn/Home/End | Kopiatu: bai. Itsatsi: aurrez galdetzen dizu | Askatu teklak (jarraian)          |
| **xfce4-terminal, GNOME Terminal, Tilix** | Ctrl+Ins, Shift+Ins (ezin da aldatu)          | Ez                               | Instalatu arbel-tresna bat; erabili Ctrl+C/X/V |
| **PyCharm eta beste JetBrains terminalak** | –                                            | Ez                               | Instalatu arbel-tresna bat               |

### Ghostty

Berez, Ghostty-k **Ctrl+Ins** erabiltzen du bere hautapena kopiatzeko eta **Shift+Ins** hautapen primarioa
itsasteko, beraz tekla horiek ez dira inoiz Navigator-era iristen. Shift+PgUp, Shift+PgDn, Shift+Home eta Shift+End
ere erabiltzen ditu korritzeko, eta editoreak testua markatzeko behar ditu. Gehitu hau Ghostty-ren konfigurazio-
fitxategian eta berrabiarazi Ghostty (itxi leiho guztiak; ez da nahikoa fitxa berri bat):

```
keybind = ctrl+insert=unbind
keybind = shift+insert=unbind
keybind = shift+page_up=unbind
keybind = shift+page_down=unbind
keybind = shift+home=unbind
keybind = shift+end=unbind
```

Ghostty-n bertan kopiatu eta itsats dezakezu oraindik Ctrl+Shift+C eta Ctrl+Shift+V erabiliz.

Ghostty-k baimena eskatzen du programa batek arbela *irakur* dezan. Arbel-tresnarik instalatuta ez baduzu, Navigator-ek
ez du zure erantzunaren zain egongo, eta bere azken kopia itsatsiko du. Navigator-i arbela galdetu gabe irakurtzen
uzteko, gehitu:

```
clipboard-read = allow
```

Ghostty-k zein tekla lotzen dituen ikusteko, exekutatu `ghostty +list-keybinds --default`.

### xfce4-terminal, GNOME Terminal, Tilix

Terminal hauek guztiak liburutegi berean oinarrituta daude (VTE), eta berak kudeatzen ditu **Ctrl+Ins** (kopiatu) eta
**Shift+Ins** (hautapen primarioa itsatsi). Ez dago tekla horiek itzultzeko ezarpenik, beraz erabili **Ctrl+C / Ctrl+X /
Ctrl+V** (edo Ctrl+Alt+C / X / V) horren ordez.

Programa baten arbela erabiltzeko eskaerak ere ez dituzte kontuan hartzen, beraz Navigator-etik kanpora kopiatzeko
**arbel-tresna bat beharrezkoa da**.

**xfce4-terminal**-en, ireki ere *Edit > Preferences > Advanced* eta aktibatu **Disable all menu access keys** eta
**Disable menu shortcut key**. Bestela, terminalak bere menuak irekitzen ditu Alt+E, Alt+F, Alt+V, Alt+T, Alt+B,
Alt+H eta F10 sakatzean, Navigator-ek erabiltzen dituen teklak. Honek ez du arbelarekin zerikusirik, baina hurrengo
topatuko zenukeen gauza da.

### PyCharm eta beste JetBrains IDEak

Integratutako terminalak ez ditu kontuan hartzen programa baten arbela erabiltzeko eskaerak, beraz instalatu arbel-tresna
bat. *Sistemako arbela* desaktibatuta, Navigator-en barruan kopiatzeak eta itsasteak tresnarik gabe dabiltza.

## Arbel-tresnarik gabe

Navigator-ek arbel-tresnarik instalatuta ez dagoenean ere funtzionatzen du:

- **Navigator-en barruan** kopiatzea eta itsastea dabiltza. Mahaigainaren arbela irakurri ezin denean, Navigator-ek
  bere azken kopia itsasten du. Hori lehen aldiz gertatzen denean, mezu batek arbel-tresna bat instalatzea iradokitzen
  du.
- Navigator-etik **beste programetara** kopiatzea zure terminalak eskaera onartzen badu bakarrik dabil (Ghostty-k
  onartzen du; xfce4-terminal, GNOME Terminal eta PyCharm-ek ez).
- Beste programetatik **Navigator-era** itsastea beti dabil zure terminalaren itsasteko tekla propioarekin
  (Ctrl+Shift+V).

Arazoa da Navigator-en Itsatsi aginduak orduan *Navigator-en kopiatu zenuen azken gauza* itsats dezakeela, beste programa
batean geroztik kopiatu duzuna ordez.

## Urruneko zerbitzari batean ssh bidez

Navigator beste makina batean ssh bidez exekutatzen duzunean, Navigator *han* exekutatzen da, baina nahi duzun arbela
*zure* ordenagailuan dago. Zerbitzariko arbel-tresna batek ezin du bakarrik lagundu: zerbitzariak ez du mahaigainik,
beraz han `xclip`-ek ez du testua non jarri. Zubia egiteko hiru modu daude, eta bat baino gehiago erabil ditzakezu.

**Navigator-en barruan kopiatzea eta itsastea beti dabil**, ezarri duzuna edozein dela ere. Zure ordenagailuko arbela
eskura ezin denean, Navigator-ek bere azken kopia itsasten du.

### Itsasten: zure terminalaren itsasteko tekla

Zure terminalaren itsasteko modu propioak (normalean **Ctrl+Shift+V**, edo bere menua) zure arbel lokala ssh saioan
idazten du. Ez du konfiguraziorik behar eta zure ordenagailuko testua ekartzeko modurik azkarrena da, ez baita ezer
atzera bidaiatu behar hura ekartzeko. Navigator-en Itsatsi teklak Navigator-en barruan kopiatutako testurako baino ez
dira behar.

### Kopiatzen: zure terminala (OSC 52)

Navigator-ek zure terminal lokalari eskatzen dio kopiatutako testua zure arbelean jartzeko, OSC 52 izeneko terminal-
eginbide bat erabiliz. Eskaera ssh konexioan zehar doa beste edozein irteera bezala, beraz ez du ezer behar zerbitzarian.
Dabilen ala ez zure terminal **lokalaren** araberakoa da:

| Terminala                                 | Kopiatu kanpora                                  |
|-------------------------------------------|--------------------------------------------------|
| Ghostty, WezTerm, foot                    | Dabil                                            |
| kitty                                     | Dabil (`clipboard_control`-ek `write-clipboard` onartu behar du, berez egiten duen bezala) |
| Alacritty                                 | Dabil (`[terminal]`-eko `osc52` ez da `Disabled` izan behar) |
| xfce4-terminal, GNOME Terminal, Tilix     | Ez da onartzen; erabili X11 birbidalketa (jarraian) |
| PyCharm eta beste JetBrains terminalak    | Ez da onartzen                                   |

Zure terminala Navigator gabe probatzeko, exekutatu hau zerbitzarian eta gero itsatsi zure ordenagailuan:

```sh
printf '\e]52;c;%s\a' "$(printf hello | base64)"
```

`hello` iristen bada, Navigator-etik kopiatzeak ere dabil. Ez bada iristen, zure terminalak OSC 52 baztertzen du.

OSC 52-k arbela *irakur* ere dezake, baina terminal gehienek uko egiten diote edo aurrez galdetzen dizute, beraz
itsasteko erabili terminalaren itsasteko tekla.

### Bi norabideetan: X11 birbidalketa

ssh-k X11 konexioak eraman ditzake zerbitzaritik zure ordenagailura. Orduan zerbitzariak zure mahaigainera daraman
`DISPLAY` bat lortzen du, eta zerbitzariko Navigator-en arbel-tresnak **zure** arbelera heltzen da, kopiatzeko eta
itsasteko, zure terminalak zer onartzen duen kontuan hartu gabe.

Hau behar duzu:

- **Zure ordenagailuan**: X zerbitzari bat. X11 mahaigain guztiek dute; Wayland-en, XWayland-ek egiten du lana eta
  arbela Wayland programekin partekatzen du.
- **Zerbitzarian**: `xclip` (edo `xsel`) eta `xauth` (`sudo apt install xclip xauth`, edo `sudo dnf install xclip
  xorg-x11-xauth`), eta `X11Forwarding yes` `/etc/ssh/sshd_config` fitxategian, banaketa gehienek ezarrita dakartzatena.
  Egiaztatu `sudo sshd -T | grep -i x11forwarding` komandoarekin.

Gero konektatu **`-Y`** erabiliz:

```sh
ssh -Y user@server
```

Lehen aldian, `/usr/bin/xauth: file /home/user/.Xauthority does not exist` ikus dezakezu. Kaltegabea da: `xauth`-ek
fitxategia sortzen du eta mezua ez da itzultzen. Dabilela egiaztatzeko:

```sh
echo $DISPLAY                            # something like localhost:10.0
echo hello | xclip -selection clipboard  # then paste on your computer
```

Hasi Navigator saio horretatik beretik, *Sistemako arbela* aktibatuta. Zerbitzari horretara konektatzen zaren bakoitzean
X11 birbidaltzeko, gehitu hau zure ordenagailuko `~/.ssh/config` fitxategian:

```
Host server
    ForwardX11 yes
    ForwardX11Trusted yes
```

Jakin beharrekoak:

- **Segurtasuna.** `-Y`-k zerbitzariari zure X saioa fidatzen dio: bertako programa batek, edo hango root-ek, zure
  tekla-sakatzeak, zure pantaila eta zure arbela irakur ditzake konektatuta zauden bitartean. Erabili soilik fidatzen
  zaren zerbitzariekin. `-X` hutsak zerbitzaria mugatzen du, baina murrizketak `xclip`-i zure arbela irakurtzea ere
  eragotz diezaioke, beraz agian itsasteak ez du funtzionatuko.
- **Itsasteak atzerapen txiki bat du.** Navigator-en Itsatsi bakoitzak `xclip` abiarazten du zerbitzarian, eta honek
  zure arbela sarean zehar ekartzen du. Ehun milisegundo gutxi normalak dira Interneten. Zure terminalaren itsasteko
  teklak bidaia saihesten du. Ekartzeak 2 segundo baino gehiago badarama, Navigator-ek amore ematen du eta bere azken
  kopia itsasten du.
- **Kopia bat desager daiteke deskonektatzean.** `xclip`-ek kopiatutako testua zerbitzatzen jarraitzen du zerbitzaritik,
  beraz itsatsi zure ordenagailuko beste nonbait irten aurretik gero behar baduzu.

### tmux edo screen barruan

**tmux** barruan, utzi tmux-i OSC 52 kopia-eskaerak zure terminalera pasatzen gehituz hau `~/.tmux.conf` fitxategian:

```
set -g set-clipboard on
```

X11 birbidalketak tmux-en dabil, tmux saioa birbidalketadun ssh saio batetik hasi bada. Lehenago sortutako saio batek,
edo konexio berri batetik berriro atxikitakoak, `DISPLAY` zaharra mantentzen du. Exekutatu han `export DISPLAY=...`
balio berriarekin, edo hasi Navigator tmux leiho berri batean.

Terminal batek zaborra inprimatzen badu kopiatzean, terminal-bidea desaktiba dezakezu Navigator `NAVKIT_CLIPBOARD=off
nav` bidez abiaraziz.

## Arazoak konpontzea

**Kopiatzeak ez du ezer egiten, edo testua ez da beste programetara iristen.**
Ez dago arbel-tresnarik instalatuta, eta zure terminalak Navigator-en eskaera baztertzen du. Instalatu `xclip` edo
`wl-clipboard` (ikus [Hasiera azkarra](#hasiera-azkarra)).

**Itsasteak testu zaharra itsasten du, ez beste programa batean kopiatu berri dudana.**
Navigator-ek ezin izan du mahaigainaren arbela irakurri eta bere azken kopia erabili du. Instalatu arbel-tresna bat.
Ghostty-n `clipboard-read = allow` ere ezar dezakezu. Ordura arte, erabili zure terminalaren itsasteko tekla
(Ctrl+Shift+V).

**Shift+Ins-ek Ctrl+V-k baino gauza desberdina itsasten du.**
Zure terminalak Shift+Ins hartu du eta *hautapen primarioa* (nonbait nabarmendu duzun azken testua) itsatsi du arbelaren
ordez. Ghostty-n, askatu goian erakutsi bezala. xfce4-terminal eta GNOME Terminal-en, erabili Ctrl+V.

**Tekla batek ez du ezer egiten.**
Seguruenik zure terminalak edo mahaigainak tekla hori gordetzen du. Navigator-en iturburu-kopia batetik benetan zer
iristen den ikus dezakezu:

```sh
./venv/bin/python tools/keyprobe.py
```

Sakatu tekla. Ezer inprimatzen ez bada, terminalak gorde du. Sakatu `q` birritan irteteko. Erabili goian zerrendatutako
beste tekla bat, edo lotu zurea (hurrengo atala).

**Ssh bidez, kopiatutako testua ez da inoiz nire ordenagailura iristen.**
Zerbitzariak ez du mahaigainik, eta zure terminal lokalak OSC 52 baztertzen du. Erabili X11 birbidalketa (`ssh -Y`),
edo OSC 52 onartzen duen terminal bat; ikus [Urruneko zerbitzari batean ssh bidez](#urruneko-zerbitzari-batean-ssh-bidez).

**Ssh bidez, itsasteak une bat hartzen du.**
X11 birbidalketarekin, itsatsi bakoitzak zure arbela sarean zehar ekartzen du. Erabili zure terminalaren itsasteko tekla
(Ctrl+Shift+V) zure ordenagailuko testurako; ez du bidaiarik behar.

**Terminal batean dabil eta beste batean ez.**
Espero daitekeena da. Begiratu terminal hori [Terminalei buruzko oharrak](#terminalei-buruzko-oharrak) atalean.

## Teklak aldatzea

Tekla guztiak zureak dira aldatzeko, **Aukerak > Konfigurazioa > Laster-teklak** atalean, edo
`~/.config/navigator/keybindings.ini` fitxategian. Komando batek tekla asko izan ditzake, komaz bereizita:

```ini
clipboard_cut = shift+delete, ctrl+x, ctrl+alt+x
clipboard_copy = ctrl+insert, ctrl+c, ctrl+alt+c
clipboard_paste = shift+insert, ctrl+v, ctrl+alt+v
```

Tekla bat komando bakar bati dagokio leku berean. Editorean Ctrl+C beste zerbaiti emateko, kendu lehenik
`clipboard_copy` komandoari.

Navigator-ek fitxategia lehenetsi guztiekin idazten du lehen aldiz abiatzen denean, eta bertan idatzitakoa mantentzen
du. Zure fitxategia lehenetsien aldaketa bat baino zaharragoa bada, zure tekla zaharrak mantentzen ditu. Aukeratu
komandoa Laster-teklak elkarrizketa-koadroan eta sakatu **Lehenetsia** berriak hartzeko.
