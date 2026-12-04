# Kopijavimas ir įdėjimas Navigator programoje

Kopijuoti ir įdėti terminalo programoje nėra taip paprasta, kaip atrodo. Navigator neturi savo lango, todėl negali
tiesiogiai kreiptis į jūsų darbalaukio iškarpinę, kaip tai daro grafinis redaktorius. Iškarpinę pasiekti galima dviem
būdais:

- **Maža iškarpinės programa**, įdiegta jūsų kompiuteryje (`xclip` arba `xsel` X11 aplinkoje, `wl-clipboard`
  Wayland aplinkoje). Navigator perduoda tekstą programai, o ši įdeda jį į iškarpinę. Tai patikimas būdas.
- **Jūsų terminalas.** Navigator gali paprašyti terminalo įdėti tekstą į iškarpinę arba perskaityti ją atgal.
  Vieni terminalai tai daro, kiti pirma paklausia jūsų, treti prašymą visiškai ignoruoja.

Be to, terminalai pasilieka kai kuriuos klavišus sau, todėl vienoje terminale kopijuojantis klavišas kitoje gali
visai nepasiekti Navigator. Šiame vadove aiškinama, kas kur veikia ir kaip viską sutvarkyti, kad tiesiog veiktų.

## Greita pradžia

1. **Įdiekite iškarpinės programą.** Išsiaiškinkite, kokio tipo darbalaukio seansą naudojate:

   ```sh
   echo $XDG_SESSION_TYPE
   ```

   Tada įdiekite jam skirtą programą:

   | Seansas   | Debian, Ubuntu, Mint          | Fedora                         |
   |-----------|-------------------------------|--------------------------------|
   | `x11`     | `sudo apt install xclip`      | `sudo dnf install xclip`       |
   | `wayland` | `sudo apt install wl-clipboard` | `sudo dnf install wl-clipboard` |

   `xsel` tinka lygiai taip pat kaip `xclip`; reikia tik vienos iš jų.

2. **Redaktoriuje naudokite Ctrl+C, Ctrl+X ir Ctrl+V.** Jie veikia visuose iki šiol išbandytuose terminaluose.

3. **Jei naudojate Ghostty**, įrašykite šias eilutes į `~/.config/ghostty/config` (arba `config.ghostty`) ir
   paleiskite Ghostty iš naujo:

   ```
   keybind = ctrl+insert=unbind
   keybind = shift+insert=unbind
   ```

Daugumai žmonių to pakanka. Likusi vadovo dalis yra smulkmenos. Paleidžiate Navigator serveryje per ssh? Žr.
[Nuotoliniame serveryje per ssh](#nuotoliniame-serveryje-per-ssh).

## Klavišai

Klavišai priklauso nuo to, kur Navigator esate.

### Redaktoriuje (F4)

| Veiksmas                                   | Klavišai                            |
|--------------------------------------------|-------------------------------------|
| Kopijuoti                                  | **Ctrl+C**, Ctrl+Ins arba Ctrl+Alt+C |
| Iškirpti                                   | **Ctrl+X**, Shift+Del arba Ctrl+Alt+X |
| Įdėti                                      | **Ctrl+V**, Shift+Ins arba Ctrl+Alt+V |
| Ištrinti pažymėtą bloką jo nekopijuojant   | Ctrl+Del                            |

Visi keturi yra ir meniu *Redaguoti* viršuje (meniu juostoje, kol aktyvus redaktorius).

Kopijuoti ir iškirpti galima pažymėtą bloką. Bloką pažymėsite laikydami Shift ir judindami žymeklį arba tempdami
pelę.

Klavišų rinkinių yra trys, nes joks vienas rinkinys neveikia visur:

- **Ctrl+Ins / Shift+Del / Shift+Ins** yra originalūs DOS Navigator klavišai. Kai kurie terminalai Ctrl+Ins ir
  Shift+Ins pasilieka sau (žr. [Terminalų pastabos](#terminalų-pastabos)).
- **Ctrl+C / Ctrl+X / Ctrl+V** yra klavišai, kuriuos naudoja visos kitos programos.
- **Ctrl+Alt+C / Ctrl+Alt+X / Ctrl+Alt+V** yra atsarginis rinkinys, jei jūsų terminalas ar darbalaukis pasiima kitus
  du.

> **Atėjote iš DOS Navigator?** Jo redaktoriuje Ctrl+C, Ctrl+X ir Ctrl+V buvo puslapis žemyn, žymeklis žemyn ir
> įterpimo/perrašymo perjungiklis (WordStar klavišai). Navigator juos naudoja iškarpinei. PgDn, Down ir Ins tuos
> darbus tebeatlieka. Kiti WordStar klavišai (Ctrl+K…, Ctrl+Q…, Ctrl+E, Ctrl+S ir t. t.) pagal numatytuosius
> nustatymus taip pat nepriskirti; norėdami juos susigrąžinti, įkelkite `keybindings_wordstar.ini` per
> *Parinktys > Konfigūracija > Klavišų priskyrimai > Įkelti*, o `keybindings_dn151.ini` grąžina ir DN Ctrl+C/X/V.

### Dialogų įvesties eilutėse ir komandų eilutėje

| Veiksmas   | Klavišai                                                                                             |
|------------|------------------------------------------------------------------------------------------------------|
| Kopijuoti  | Ctrl+Ins: nukopijuoja pažymėtą tekstą arba visą eilutę, jei nieko nepažymėta. Ctrl+C kopijuoja pažymėtą tekstą. |
| Iškirpti   | Shift+Del                                                                                            |
| Įdėti      | Shift+Ins arba Ctrl+V                                                                                |

Norėdami pažymėti eilutėje tekstą, laikykite Shift ir judinkite žymeklį arba tempkite pelę.

Komandų eilutėje po skydeliais **Ctrl+E ir Ctrl+X naršo komandų istoriją atgal ir pirmyn**, todėl ten Ctrl+X
neiškerpa.

### Konsolėje (Ctrl+O)

Tekstą pažymėkite tempdami pelę arba dukart spustelėkite žodį. Tada:

| Veiksmas   | Klavišai                                                                |
|------------|-------------------------------------------------------------------------|
| Kopijuoti  | Ctrl+Ins arba Ctrl+C, kai neveikia jokia programa                       |
| Įdėti      | Jūsų terminalo įdėjimo klavišas (dažniausiai Ctrl+Shift+V) arba vidurinis pelės mygtukas |

Kai konsolėje veikia programa, Ctrl+C eina tai programai (dažniausiai ją sustabdo), kaip ir tikėtumėtės. Įdedamas
tekstas taip pat eina veikiančiai programai.

### Kiti kopijavimo būdai

- **Skaičiuotuvas**: mygtukas *Kopijuoti* (Klasikinis) ir *Skaičiuotuvas > Kopijuoti* (kiekvienas vaizdas) įdeda
  rezultatą į iškarpinę.
- **Ekrano kopijuoklis** (Alt+Shift+Ins): rodyklėmis ir Shift+rodyklėmis perkelkite bei pakeiskite srities dydį, tada
  paspauskite Enter, ir ta ekrano dalis nukopijuojama kaip tekstas -- arba išvilkite sritį pele, ir ji nukopijuojama
  atleidus mygtuką. Esc arba dešinysis spustelėjimas išeina nekopijuojant.
- **Stulpelio suma** (Alt+Ins redaktoriuje, kai įjungti vertikalūs blokai): sudeda pažymėtame stulpelyje esančius
  skaičius ir įdeda sumą į iškarpinę.

## Pelė ir pirminis žymėjimas

Linux sistemoje iš tikrųjų yra dvi iškarpinės:

- **iškarpinė**, kurią užpildo kopijavimas ir kurią skaito įdėjimas;
- **pirminis žymėjimas** (primary selection), kurį užpildo tiesiog teksto pažymėjimas ir kuris įdedamas vidurinį
  pelės mygtuku.

Navigator laikosi tos pačios tvarkos. Kai pele pažymite tekstą redaktoriuje, konsolėje ar įvesties eilutėje, jis
tampa pirminiu žymėjimu, o **vidurinis spustelėjimas** įdeda pirminį žymėjimą. **Dukart spustelėjus** pažymimas
žodis.

Kadangi Navigator pati naudoja pelę, paties terminalo pelės žymėjimas jos veikimo metu nepasiekiamas. Norėdami jį
vis tiek naudoti (pažymėti tekstą terminalo būdu arba pasiekti jo dešiniojo mygtuko meniu), tempdami ar spustelėdami
**laikykite Shift**. Tai veikia daugumoje terminalų.

## Jūsų terminalo įdėjimas

Jūsų terminalas turi savo įdėjimo klavišą, dažniausiai **Ctrl+Shift+V**, ir meniu punktą „Paste“. Tą įdėjimą atlieka
pats terminalas: jis „įrašo“ darbalaukio iškarpinės turinį į Navigator tarsi būtumėte jį surinkę klaviatūra. Jis
veikia nepriklausomai nuo Navigator nustatymų ir nuo to, ar įdiegta iškarpinės programa.

Todėl įdėti kitoje programoje nukopijuotą tekstą gali puikiai sektis, o kopijuoti *iš* Navigator -- ne: pirmoji
kryptis yra terminalo darbas, antroji -- Navigator.

## Nustatymas „Sistemos iškarpinė“

**Parinktys > Konfigūracija > Sistemos sąranka > Sistemos iškarpinė**

- **Įjungta** (numatytoji): kopijavimas įdeda tekstą į jūsų darbalaukio iškarpinę, todėl kitos programos gali jį
  įdėti, o įdėjimas skaito darbalaukio iškarpinę.
- **Išjungta**: Navigator laiko savo privačią iškarpinę, kaip DOS Navigator. Nieko, ką nukopijuojate, neišeina už
  Navigator ribų. Jūsų terminalo įdėjimas (Ctrl+Shift+V) vis tiek atneša tai, ką laiko darbalaukio iškarpinė.

Navigator visada pasilaiko savo paskutinio nukopijuoto teksto kopiją, kad ir kaip šis nustatymas būtų nustatytas.

## Terminalų pastabos

Kai kurie terminalai pasilieka klavišus sau, kol jų nepamato Navigator, ir skiriasi tuo, ar leidžia programai
naudoti iškarpinę.

| Terminalas                                | Pasiima sau                                   | Leidžia Navigator naudoti iškarpinę | Ką daryti                                |
|-------------------------------------------|-----------------------------------------------|----------------------------------|------------------------------------------|
| **Ghostty**                               | Ctrl+Ins, Shift+Ins, Shift+PgUp/PgDn/Home/End | Kopijuoti: taip. Įdėti: pirma paklausia jūsų | Atsieti klavišus (žemiau)         |
| **xfce4-terminal, GNOME Terminal, Tilix** | Ctrl+Ins, Shift+Ins (pakeisti negalima)       | Ne                               | Įdiegti iškarpinės programą; naudoti Ctrl+C/X/V |
| **PyCharm ir kiti JetBrains terminalai**  | –                                             | Ne                               | Įdiegti iškarpinės programą              |

### Ghostty

Pagal numatytuosius nustatymus Ghostty **Ctrl+Ins** naudoja savo žymėjimui kopijuoti, o **Shift+Ins** pirminiam
žymėjimui įdėti, todėl šie klavišai Navigator nepasiekia. Jis taip pat naudoja Shift+PgUp, Shift+PgDn, Shift+Home ir
Shift+End slinkčiai, o redaktoriui jų reikia tekstui žymėti. Įrašykite tai į Ghostty konfigūracijos failą ir
paleiskite Ghostty iš naujo (uždarykite visus langus; nauja kortelė nepakanka):

```
keybind = ctrl+insert=unbind
keybind = shift+insert=unbind
keybind = shift+page_up=unbind
keybind = shift+page_down=unbind
keybind = shift+home=unbind
keybind = shift+end=unbind
```

Pačiame Ghostty vis tiek galite kopijuoti ir įdėti klavišais Ctrl+Shift+C ir Ctrl+Shift+V.

Ghostty paprašo leidimo, kol programa gali *skaityti* iškarpinę. Jei neįdiegta iškarpinės programa, Navigator
nelaukia jūsų atsakymo ir įdeda savo paskutinę kopiją. Kad Navigator galėtų skaityti iškarpinę nieko nepaklausdama,
pridėkite:

```
clipboard-read = allow
```

Norėdami pamatyti, kokius klavišus Ghostty priskiria, paleiskite `ghostty +list-keybinds --default`.

### xfce4-terminal, GNOME Terminal, Tilix

Visi šie terminalai sukurti ant tos pačios bibliotekos (VTE), kuri pati tvarko **Ctrl+Ins** (kopijuoti) ir
**Shift+Ins** (įdėti pirminį žymėjimą). Šių klavišų atiduoti nėra kaip, todėl vietoj jų naudokite **Ctrl+C / Ctrl+X
/ Ctrl+V** (arba Ctrl+Alt+C / X / V).

Jie taip pat ignoruoja programos prašymus naudoti iškarpinę, todėl kopijuoti iš Navigator **būtina iškarpinės
programa**.

**xfce4-terminal** programoje taip pat atverkite *Edit > Preferences > Advanced* ir įjunkite **Disable all menu
access keys** bei **Disable menu shortcut key**. Priešingu atveju terminalas atveria savo meniu paspaudus Alt+E,
Alt+F, Alt+V, Alt+T, Alt+B, Alt+H ir F10, kuriuos naudoja Navigator. Tai nesusiję su iškarpine, bet tai kitas dalykas,
į kurį atsitrenktumėte.

### PyCharm ir kitos JetBrains IDE

Įtaisytasis terminalas ignoruoja programos prašymus naudoti iškarpinę, todėl įdiekite iškarpinės programą. Kai
*Sistemos iškarpinė* išjungta, kopijuoti ir įdėti Navigator viduje galima ir be jos.

## Be iškarpinės programos

Navigator veikia ir neįdiegus iškarpinės programos:

- Kopijavimas ir įdėjimas **Navigator viduje** veikia. Kai darbalaukio iškarpinės perskaityti nepavyksta, Navigator
  įdeda savo paskutinę kopiją. Pirmą kartą taip nutikus, pranešimas pasiūlo įdiegti iškarpinės programą.
- Kopijuoti **iš Navigator** į kitas programas pavyksta tik tada, jei terminalas priima prašymą (Ghostty priima;
  xfce4-terminal, GNOME Terminal ir PyCharm -- ne).
- Įdėti **į Navigator** iš kitų programų visada pavyksta jūsų terminalo įdėjimo klavišu (Ctrl+Shift+V).

Bėda ta, kad Navigator įdėjimas tuomet gali įdėti tai, ką *paskutinį kartą nukopijavote Navigator*, o ne tai, ką po to
nukopijavote kitoje programoje.

## Nuotoliniame serveryje per ssh

Kai Navigator paleidžiate kitame kompiuteryje per ssh, ji veikia *ten*, bet jums reikalinga iškarpinė yra *jūsų*
kompiuteryje. Serverio iškarpinės programa pati vien nepadės: serveris neturi darbalaukio, todėl `xclip` ten neturi
kur dėti teksto. Spragai užpildyti yra trys būdai, ir galite naudoti kelis.

**Kopijavimas ir įdėjimas Navigator viduje veikia visada**, ką bebūtumėte nustatę. Kai jūsų kompiuterio iškarpinės
pasiekti nepavyksta, Navigator įdeda savo paskutinę kopiją.

### Įdėjimas: jūsų terminalo įdėjimo klavišas

Jūsų terminalo įdėjimas (dažniausiai **Ctrl+Shift+V** arba jo meniu) įrašo jūsų vietinę iškarpinę į ssh seansą. Jam
nereikia jokių nustatymų, ir tai greičiausias būdas atsinešti tekstą iš savo kompiuterio, nes nieko nereikia siųsti
atgal jam gauti. Navigator įdėjimo klavišų reikia tik tekstui, kurį nukopijavote pačioje Navigator.

### Kopijavimas: jūsų terminalas (OSC 52)

Navigator prašo jūsų vietinio terminalo įdėti nukopijuotą tekstą į jūsų iškarpinę, naudodama terminalo galimybę, vadinamą
OSC 52. Prašymas keliauja ssh ryšiu kaip bet kuri kita išvestis, todėl serveryje nieko daugiau nereikia. Ar tai
veiks, priklauso nuo jūsų **vietinio** terminalo:

| Terminalas                                | Kopijavimas                                      |
|-------------------------------------------|--------------------------------------------------|
| Ghostty, WezTerm, foot                    | Veikia                                           |
| kitty                                     | Veikia (`clipboard_control` turi leisti `write-clipboard`, kaip pagal numatytuosius nustatymus) |
| Alacritty                                 | Veikia (`osc52` skiltyje `[terminal]` negali būti `Disabled`) |
| xfce4-terminal, GNOME Terminal, Tilix     | Nepalaikoma; naudokite X11 persiuntimą (žemiau)  |
| PyCharm ir kiti JetBrains terminalai      | Nepalaikoma                                      |

Norėdami patikrinti savo terminalą be Navigator, paleiskite tai serveryje, tada įdėkite savo kompiuteryje:

```sh
printf '\e]52;c;%s\a' "$(printf hello | base64)"
```

Jei `hello` atkeliauja, tai kopijavimas iš Navigator taip pat veiks. Jei ne, jūsų terminalas ignoruoja OSC 52.

OSC 52 gali ir *skaityti* iškarpinę, bet dauguma terminalų atsisako arba pirma paklausia, todėl įdėjimui naudokite
terminalo įdėjimo klavišą.

### Abi kryptys: X11 persiuntimas

ssh gali nešti X11 ryšius iš serverio atgal į jūsų kompiuterį. Tada serveris gauna `DISPLAY`, vedantį į jūsų
darbalaukį, ir serveryje esanti Navigator iškarpinės programa pasiekia **jūsų** iškarpinę -- kopijuoti ir įdėti,
kad ir ką palaikytų jūsų terminalas.

Jums reikia:

- **Jūsų kompiuteryje**: X serverio. Jį turi kiekvienas X11 darbalaukis; Wayland aplinkoje tą darbą atlieka
  XWayland ir dalijasi iškarpine su Wayland programomis.
- **Serveryje**: `xclip` (arba `xsel`) ir `xauth` (`sudo apt install xclip xauth` arba `sudo dnf install xclip
  xorg-x11-xauth`), taip pat `X11Forwarding yes` faile `/etc/ssh/sshd_config`, kurį daugelis distribucijų jau
  nustato. Patikrinkite komanda `sudo sshd -T | grep -i x11forwarding`.

Tada prisijunkite su **`-Y`**:

```sh
ssh -Y user@server
```

Pirmą kartą galite pamatyti `/usr/bin/xauth: file /home/user/.Xauthority does not exist`. Tai nekenkia: `xauth`
sukuria failą ir pranešimas daugiau nebepasirodo. Patikrinti, ar veikia:

```sh
echo $DISPLAY                            # something like localhost:10.0
echo hello | xclip -selection clipboard  # then paste on your computer
```

Paleiskite Navigator iš to paties seanso, kai *Sistemos iškarpinė* įjungta. Norėdami kiekvieną kartą jungdamiesi
prie to serverio persiųsti X11, pridėkite tai į `~/.ssh/config` savo kompiuteryje:

```
Host server
    ForwardX11 yes
    ForwardX11Trusted yes
```

Ką verta žinoti:

- **Saugumas.** `-Y` suteikia serveriui pasitikėjimą jūsų X seansu: jame veikianti programa ar bet kas, turintis ten
  root teises, jums prisijungus gali skaityti jūsų klavišų paspaudimus, ekraną ir iškarpinę. Naudokite tik su
  serveriais, kuriais pasitikite. Paprastas `-X` serverį apriboja, bet apribojimas gali neleisti ir `xclip` skaityti
  jūsų iškarpinės, todėl įdėjimas gali neveikti.
- **Įdėjimas šiek tiek vėluoja.** Kiekvienas Navigator įdėjimas serveryje paleidžia `xclip`, kuris gauna jūsų
  iškarpinę tinklu. Internete kelių šimtų milisekundžių vėlavimas yra normalus. Jūsų terminalo įdėjimo klavišas
  apeina kelionę tinklu. Jei gavimas trunka ilgiau nei 2 sekundes, Navigator pasiduoda ir įdeda savo paskutinę
  kopiją.
- **Nukopijuotas tekstas gali dingti atsijungus.** `xclip` toliau teikia nukopijuotą tekstą iš serverio, todėl jei
  jo prireiks vėliau, įdėkite jį kur nors savo kompiuteryje, prieš atsijungdami.

### tmux ar screen viduje

**tmux** viduje leiskite tmux perduoti OSC 52 kopijavimo prašymus jūsų terminalui, pridėdami tai į `~/.tmux.conf`:

```
set -g set-clipboard on
```

X11 persiuntimas tmux veikia, jei tmux seansas buvo paleistas iš ssh seanso su persiuntimu. Anksčiau sukurtas arba iš
naujo prie naujo ryšio prijungtas seansas pasilaiko seną `DISPLAY`. Ten paleiskite `export DISPLAY=...` su nauja
reikšme arba paleiskite Navigator naujame tmux lange.

Jei terminalas kopijuojant spausdina nesąmones, terminalo kelią galite išjungti paleisdami Navigator su
`NAVKIT_CLIPBOARD=off nav`.

## Trikčių šalinimas

**Kopijavimas nieko nedaro arba tekstas nepasiekia kitų programų.**
Neįdiegta iškarpinės programa, o jūsų terminalas ignoruoja Navigator prašymą. Įdiekite `xclip` arba `wl-clipboard`
(žr. [Greita pradžia](#greita-pradžia)).

**Įdėjimas įdeda seną tekstą, o ne tai, ką ką tik nukopijavau kitoje programoje.**
Navigator negalėjo perskaityti darbalaukio iškarpinės ir panaudojo savo paskutinę kopiją. Įdiekite iškarpinės
programą. Ghostty galite nustatyti ir `clipboard-read = allow`. Kol to nepadarėte, naudokite terminalo įdėjimo klavišą
(Ctrl+Shift+V).

**Shift+Ins įdeda kitką nei Ctrl+V.**
Jūsų terminalas pagavo Shift+Ins ir vietoj iškarpinės įdėjo *pirminį žymėjimą* (paskutinį bet kur paryškintą
tekstą). Ghostty atsiekite jį, kaip parodyta aukščiau. xfce4-terminal ir GNOME Terminal programose naudokite Ctrl+V.

**Klavišas visai nieko nedaro.**
Tikriausiai jūsų terminalas ar darbalaukis pasilieka tą klavišą. Iš Navigator šaltinių kopijos galite pamatyti, kas
iš tikrųjų pasiekia programą:

```sh
./venv/bin/python tools/keyprobe.py
```

Paspauskite klavišą. Jei nieko neišspausdinama, terminalas jį pasiliko. Du kartus paspauskite `q`, kad išeitumėte.
Naudokite kitą aukščiau išvardytą klavišą arba priskirkite savo (kitas skyrius).

**Per ssh nukopijuotas tekstas nepasiekia mano kompiuterio.**
Serveris neturi darbalaukio, o jūsų vietinis terminalas ignoruoja OSC 52. Naudokite X11 persiuntimą (`ssh -Y`) arba
terminalą, palaikantį OSC 52; žr. [Nuotoliniame serveryje per ssh](#nuotoliniame-serveryje-per-ssh).

**Per ssh įdėjimas užtrunka.**
Su X11 persiuntimu kiekvienas įdėjimas gauna jūsų iškarpinę tinklu. Tekstui iš savo kompiuterio naudokite savo
terminalo įdėjimo klavišą (Ctrl+Shift+V); jam šios kelionės nereikia.

**Viename terminale veikia, kitame ne.**
Taip ir turi būti. Patikrinkite tą terminalą skyriuje [Terminalų pastabos](#terminalų-pastabos).

## Klavišų keitimas

Kiekvieną klavišą galite pakeisti per **Parinktys > Konfigūracija > Klavišų priskyrimai** arba faile
`~/.config/navigator/keybindings.ini`. Komanda gali turėti kelis klavišus, atskirtus kableliais:

```ini
clipboard_cut = shift+delete, ctrl+x, ctrl+alt+x
clipboard_copy = ctrl+insert, ctrl+c, ctrl+alt+c
clipboard_paste = shift+insert, ctrl+v, ctrl+alt+v
```

Tame pačiame kontekste klavišas gali priklausyti tik vienai komandai. Norėdami redaktoriuje Ctrl+C priskirti kam nors
kitam, pirma atimkite jį iš `clipboard_copy`.

Navigator pirmą kartą paleista įrašo failą su visomis numatytosiomis reikšmėmis ir toliau laiko tai, kas ten įrašyta.
Jei jūsų failas senesnis už numatytųjų reikšmių pakeitimą, jis pasilaiko jūsų senus klavišus. Klavišų priskyrimų
dialoge pasirinkite komandą ir spustelėkite **Numatytasis**, kad gautumėte naujus.
