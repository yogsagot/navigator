# Kopiešona i īlimšona Navigatorī

Kopiešona i īlimšona terminala programā ir mozuok vīnkuorša, nakai izaskotās. Navigatoram nav sova lūga, tūlab tys
navar tīši runuot ar jyusu dorbavērsmys storpliktuvi, kai to var grafiskys programys redaktors. Tam ir divi vīdi, kai jū
sasnīgt:

- **Moza storpliktuvys reike**, instaleta jyusu datorā (`xclip` voi `xsel` X11, `wl-clipboard` Wayland). Navigators
  dūd tekstu reikam, a reike nūlīk jū storpliktuvē. Tys ir drūšais vīds.
- **Jyusu terminals.** Navigators var lyugt terminalam nūlikt tekstu storpliktuvē voi nūlasēt jū atpakaļ. Daži terminali tū
  dora, daži pyrma tam jyusu vaicoj, a daži lyugumu vysā navāra.

Par tū terminali sovom vajadzeibom patur dažus taustinus, tai ka tausteņs, kurs vīnā terminalī kopej, cytā var nikod
nasasnīgt Navigatoru. Itymā pamuokā ir paskaidrōts, kas kur strōdoj i kai vysu īrekteit, kab vyss vīnkuorši darbotūs.

## Strauja suokšona

1. **Instaleit storpliktuvys reiki.** Izasynuot, kuru dorbavērsmys sesiju lītojit:

   ```sh
   echo $XDG_SESSION_TYPE
   ```

   Tod instaleit jai paredzāto reiki:

   | Sesija    | Debian, Ubuntu, Mint          | Fedora                         |
   |-----------|-------------------------------|--------------------------------|
   | `x11`     | `sudo apt install xclip`      | `sudo dnf install xclip`       |
   | `wayland` | `sudo apt install wl-clipboard` | `sudo dnf install wl-clipboard` |

   `xsel` strōdoj tai pat, kai `xclip`; vajag viņ vīnu nu jūs.

2. **Redaktorā lītojit Ctrl+C, Ctrl+X i Ctrl+V.** Jī darbojas vysūs terminalūs, kuri vēļ puorbaudeiti.

3. **Ja lītojit Ghostty**, pīvīnojit itūs rindys pi `~/.config/ghostty/config` (voi `config.ghostty`) i puorstartejit
   Ghostty:

   ```
   keybind = ctrl+insert=unbind
   keybind = shift+insert=unbind
   ```

Tys ir vyss, kū vajag lelajam daudzumam cylvāku. Itymā pamuokys atlykums ir detaļys pogys par tū. Navigatoru
darbynojit serverī ar ssh? Sk. [Attuoluos serverī ar ssh](#attuoluos-serverī-ar-ssh).

## Taustini

Taustini atkorīgi nu tuo, kur jyus esat Navigatorī.

### Redaktorā (F4)

| Kū dareit                                  | Kū spīst                            |
|--------------------------------------------|-------------------------------------|
| Kopēt                                      | **Ctrl+C**, Ctrl+Ins voi Ctrl+Alt+C |
| Izgrīzt                                    | **Ctrl+X**, Shift+Del voi Ctrl+Alt+X |
| Īlimēt                                     | **Ctrl+V**, Shift+Ins voi Ctrl+Alt+V |
| Dzēst atzeimuotū bloku bez kopiešonys      | Ctrl+Del                            |

Vysi četri ir ari izvieļnis *Redaktors* augšā (izvieļnis joslā, kamēr redaktors ir aktivs).

Kopēt i Izgrīzt strōdoj ar atzeimuotū bloku. Kab atzeimuotu bloku, turit Shift, puorvītojūt kursoru, voi vylkit ar
pelli.

Ir tryus taustinu kuopys, jo nikuo vīna kuopa nadarbojas vysur:

- **Ctrl+Ins / Shift+Del / Shift+Ins** ir oriģinalī DOS Navigator taustini. Daži terminali patur Ctrl+Ins i Shift+Ins
  sev (sk. [Terminalu pīzeimes](#terminalu-pīzeimes)).
- **Ctrl+C / Ctrl+X / Ctrl+V** ir taustini, kurus lītoj vysys cytys programys.
- **Ctrl+Alt+C / Ctrl+Alt+X / Ctrl+Alt+V** ir rezerves kuopa, ja jyusu terminals voi dorbavērsma jem cytys divys.

> **Nu DOS Navigator?** Jō redaktorā Ctrl+C, Ctrl+X i Ctrl+V bejā lopys iz prīkšu, kursors iz leju i īsprīžšonys/
> puorrokstīšonys pōrslēgs (WordStar taustini). Navigators tūs lītoj storpliktuvei. PgDn, Down i Ins tuos dorbus dora
> vēļ jupruojom. Cytys WordStar taustinu kuopys (Ctrl+K…, Ctrl+Q…, Ctrl+E, Ctrl+S i tai tuoļuok) pēc nūklusātuo ari nav
> pīsaistātys; īladuojit `keybindings_wordstar.ini` nu *Īstatejumi > Konfiguraceja > Taustenu pīsaiste > Īlad…*,
> kab tūs atgrīztu, voi `keybindings_dn151.ini`, kab ari DN Ctrl+C/X/V atgrīztu.

### Dialogu īvodrindys i komandrinda

| Kū dareit | Kū spīst                                                                                             |
|-----------|------------------------------------------------------------------------------------------------------|
| Kopēt     | Ctrl+Ins: kopej atlasi, voi vysu rindu, ja nikas nav atlaseits. Ctrl+C kopej atlasi.                |
| Izgrīzt   | Shift+Del                                                                                            |
| Īlimēt    | Shift+Ins voi Ctrl+V                                                                                 |

Kab atlaseitu tekstu rindā, turit Shift i puorvītojit kursoru, voi vylkit ar pelli.

Komandrindā zam paneļim **Ctrl+E i Ctrl+X īt atpakaļ i iz prīkšu pa komandu vāsturi**, tūlab Ctrl+X tī neizgrīž.

### Konsulē (Ctrl+O)

Atlaseit tekstu, vylkūt ar pelli, voi dubultklikšķynojit iz vuorda. Tod:

| Kū dareit | Kū spīst                                                                |
|-----------|-------------------------------------------------------------------------|
| Kopēt     | Ctrl+Ins, voi Ctrl+C, kod nikuo programa nadarbojas                     |
| Īlimēt    | Jyusu terminala pošu īlimšonys tausteņs (parosti Ctrl+Shift+V), voi vydyuka klikšķs |

Kod konsulē darbojas programa, Ctrl+C aiziet iz itū programu (parosti, kab jū apstuotu), kai i vajag. Teksts, kuru
īlimējat, aiziet ari iz darbojūšū programu.

### Cyti kopiešonys vīdi

- **Kalkulators**: poga *Kopēt* (Classic) i *Kalkulators > Kopēt* (kotra seja) nūlīk rezultatu storpliktuvē.
- **Ekrana tvārējs** (Alt+Shift+Ins): puorvītojit i izmaineit apgabalu ar bulteņu taustinim i Shift+bulteņim, tod spīdit
  Enter, kab kopātu itū ekrana daļu kai tekstu -- voi izvylkit apgabalu ar pelli, i tys teik kopāts, kod atlaižat.
  Esc voi lobuo klikšķs puorīt prom bez kopiešonys.
- **Kolonys summa** (Alt+Ins redaktorā, ar vertikalim blokim): saskaita skaitļus atzeimuotajā kolonā i nūlīk
  kūpsummu storpliktuvē.

## Pele i primaruo atlase

Linuxā faktiski ir divejis storpliktuvis:

- **storpliktuve**, kuru pyld Kopēt i nu kuras lasa Īlimēt;
- **primaruo atlase**, kuru pyld pat teksta atlasešona i kuru īlimej ar vydyuko pelis pogu.

Navigators sekoj tai pat sapratnei. Kod redaktorā, konsulē voi īvodrindā jyus izavylkat tekstu, tys kļyust par primaru
atlasi, a **vydyuka klikšķs** īlimej primaru atlasi. **Dubultklikšķs** atlasa vuordu.

Tai ka Navigators pats lītoj pelli, jyusu terminala pošu pelis atlase tī nav pīejama, kamēr Navigators strōdoj. Kab to
tūmār lītotu (atlaseitu tekstu terminala vīdā voi attaisītu jō lobuo klikšķa izvieļni), **turit Shift**, vylkūt voi
klikšķynojūt. Tys darbojas lelajā daļā terminalu.

## Jyusu terminala pošu īlimšona

Jyusu terminalam ir sovs īlimšonys tausteņs, parosti **Ctrl+Shift+V**, i īraksts Īlimēt jō izvieļnī. Tū īlimšonu dora
terminals: tys rakstoj dorbavērsmys storpliktuves saturu Navigatorī, kai jyus tū byutu rakstejuši. Tys strōdoj
neatkorīgi nu Navigatora īstatejumim i tuo, voi storpliktuvys reike ir instaleta.

Tūlab teksta īlimšona nu cytys programys var strōduot lobi, kamēr kopiešona *nu* Navigatora nā: pyrmū vārsmi dora
terminals, ūtrū -- Navigators.

## Īstatejums „Sistemys storpliktuve”

**Īstatejumi > Konfiguraceja > Sistemys īstateišona > Sistemys storpliktuve**

- **Īslēgts** (nūklusātais): Kopēt nūlīk tekstu jyusu dorbavērsmys storpliktuvē, tai ka cytys programys var tū īlimēt,
  a Īlimēt lasa dorbavērsmys storpliktuvi.
- **Izslēgts**: Navigators patur sovu privatū storpliktuvi, kai DOS Navigator. Nikas, kū kopejat, nasaiet ora nu
  Navigatora. Jyusu terminala pošu īlimšona (Ctrl+Shift+V) vysod atnas tū, kas ir dorbavērsmys storpliktuvē.

Navigators vysod patur sovu kopeju pādejam kopātajam, lai kai itys ir īstateits.

## Terminalu pīzeimes

Daži terminali patur taustinus sev, pyrma nakai Navigators jūs radz, i atškeras tymā, voi atļaun programai lītuot
storpliktuvi.

| Terminals                                 | Patur sev                                     | Atļaun Navigatoram lītuot storpliktuvi | Kū dareit                                |
|-------------------------------------------|-----------------------------------------------|----------------------------------|------------------------------------------|
| **Ghostty**                               | Ctrl+Ins, Shift+Ins, Shift+PgUp/PgDn/Home/End | Kopēt: jā. Īlimēt: pyrma tam vaicoj | Atsaisteit taustinus (zam)              |
| **xfce4-terminal, GNOME Terminal, Tilix** | Ctrl+Ins, Shift+Ins (navar maineit)           | Nā                               | Instaleit storpliktuvys reiki; lītojit Ctrl+C/X/V |
| **PyCharm i cyti JetBrains terminali**    | –                                             | Nā                               | Instaleit storpliktuvys reiki            |

### Ghostty

Pēc nūklusātuo Ghostty lītoj **Ctrl+Ins**, kab kopātu sovu atlasi, i **Shift+Ins**, kab īlimātu primaru atlasi, tai ka
itī taustini nikod nasasnādz Navigatoru. Tys lītoj ari Shift+PgUp, Shift+PgDn, Shift+Home i Shift+End ritynuošonai,
kuri vajadzeigi redaktoram teksta atzeimiešonai. Pīvīnojit itū pi Ghostty konfiguracejis faila i puorstartejit Ghostty
(aiztaiseit vysus lūgus; jauna šķierkļa nateik):

```
keybind = ctrl+insert=unbind
keybind = shift+insert=unbind
keybind = shift+page_up=unbind
keybind = shift+page_down=unbind
keybind = shift+home=unbind
keybind = shift+end=unbind
```

Jyus vēļ varat kopēt i īlimēt pošā Ghostty ar Ctrl+Shift+C i Ctrl+Shift+V.

Ghostty vaicoj atļauju, pyrma nakai programa drīkst *lasēt* storpliktuvi. Ja storpliktuvys reikys nav instaletys, Navigators
negaida jyusu atbildi i īlimej sovu pādejū kopeju. Kab Navigators varātu lasēt storpliktuvi bez vaicuošonys, pīvīnojit:

```
clipboard-read = allow
```

Kab radzātu, kuri taustini Ghostty ir pīsaisteti, palaidit `ghostty +list-keybinds --default`.

### xfce4-terminal, GNOME Terminal, Tilix

Itī terminali vysi ir veidoti ar vīnu bibliotaku (VTE), kura pate apstrōdoj **Ctrl+Ins** (kopēt) i **Shift+Ins** (īlimēt
primaru atlasi). Nav īstatejuma, kab itūs taustinus atdūtu, tūlab lītojit **Ctrl+C / Ctrl+X / Ctrl+V** (voi
Ctrl+Alt+C / X / V).

Jī ari ignorej programys lyugumus lītuot storpliktuvi, tai ka **storpliktuvys reike ir vajadzeiga**, kab kopātu nu
Navigatora.

**xfce4-terminal** ari attaiseit *Edit > Preferences > Advanced* i īslēdzit **Disable all menu access keys** i
**Disable menu shortcut key**. Cytaiž terminals attaisa sovys izvieļnis pa Alt+E, Alt+F, Alt+V, Alt+T, Alt+B, Alt+H i F10,
kuras lītoj Navigators. Tam nikuo nav kūpeiga ar storpliktuvi, bet tys ir nuokamais, ar kū jyus sasadurat.

### PyCharm i cyti JetBrains IDE

Īvītotais terminals ignorej programys lyugumus lītuot storpliktuvi, tūlab instaleit storpliktuvys reiki. Ar izslēgtu
*Sistemys storpliktuve* kopiešona i īlimšona Navigatora īškā strōdoj bez tuos.

## Bez storpliktuvys reikys

Navigators strōdoj ari bez instaletys storpliktuvys reikys:

- Kopiešona i īlimšona **Navigatora īškā** strōdoj. Kod dorbavērsmys storpliktuvi navar nūlasēt, Navigators īlimej
  sovu pādejū kopeju. Pyrmū reizi, kod tys nūteik, zinuojums īdūd instaleit storpliktuvys reiki.
- Kopiešona **nu Navigatora** cytom programom strōdoj viņ tod, ja jyusu terminals pījam lyugumu (Ghostty pījam;
  xfce4-terminal, GNOME Terminal i PyCharm nā).
- Īlimšona **Navigatorī** nu cytom programom vysod strōdoj ar jyusu terminala pošu īlimšonys taustinu (Ctrl+Shift+V).

Kluda ir tymā, ka Navigatora Īlimēt tod var īlimāt tū, kū *jyus pādejū reizi kopējat Navigatorī*, a na tū, kū jyus
kopējat cytā programā piec tam.

## Attuoluos serverī ar ssh

Kod jyus darbynojat Navigatoru cytā mašinā ar ssh, Navigators strōdoj *tī*, bet storpliktuve, kuras jyus gribit, ir
*jyusu* datorā. Storpliktuvys reike serverī pate nikuo nasaškēr: serverim nav dorbavērsmys, tūlab `xclip` tī navar kur
nūlikt tekstu. Ir tryus vīdi, kai šū spraugu pōrsaitēt, i varat lītuot vairokus.

**Kopiešona i īlimšona Navigatora īškā vysod strōdoj**, lai kū jyus īrektejat. Kod jyusu datora storpliktuvi navar
sasnīgt, Navigators īlimej sovu pādejū kopeju.

### Īlimšona: jyusu terminala īlimšonys tausteņs

Jyusu terminala pošu īlimšona (parosti **Ctrl+Shift+V**, voi jō izvieļnis) rakstoj jyusu vītejū storpliktuvi ssh sesijā.
Tai nikuo nav jūīrekteis i tys ir ātruokais vīds, kai īnest tekstu nu sova datora, jo nikuo nav jūsyuta atpakaļ, kab tū
nūlasētu. Navigatora pošu Īlimēt taustini ir vajadzeigi viņ tekstam, kuru jyus kopējat Navigatorī.

### Kopiešona: jyusu terminals (OSC 52)

Navigators lyudz jyusu vītejū terminalu nūlikt kopāto tekstu jyusu storpliktuvē, lītojūt terminala īspieju, kuru sauc
OSC 52. Lyugums īt pa ssh savīnuojumu kai kotra cyta izvade, tūlab serverī nikuo nav jūīrekteis. Vai tys strōdoj,
atkorīgs nu jyusu **vītejuo** terminala:

| Terminals                                 | Kopiešona ora                                    |
|-------------------------------------------|--------------------------------------------------|
| Ghostty, WezTerm, foot                    | Strōdoj                                          |
| kitty                                     | Strōdoj (`clipboard_control` juoļaun `write-clipboard`, kai tys ir nūklusātai) |
| Alacritty                                 | Strōdoj (`osc52` sadaļā `[terminal]` nadrīkst byut `Disabled`) |
| xfce4-terminal, GNOME Terminal, Tilix     | Natyur; lītojit X11 puorsyuteišonu (zam)         |
| PyCharm i cyti JetBrains terminali        | Natyur                                           |

Kab puorbaudeitu sovu terminalu bez Navigatora, palaidit itū komandu serverī i tod īlimejit sovā datorā:

```sh
printf '\e]52;c;%s\a' "$(printf hello | base64)"
```

Ja `hello` atnuok, kopiešona nu Navigatora ari strōdos. Ja nā, jyusu terminals ignorej OSC 52.

OSC 52 var ari *lasēt* storpliktuvi, bet lelais daudzums terminalu atsoka voi pyrma tam vaicoj, tūlab īlimšonai
lītojit terminala īlimšonys taustinu.

### Obejīm vīdim: X11 puorsyuteišona

ssh var puorsyuteit X11 savīnuojumus nu servera atpakaļ iz jyusu datoru. Tod serveris sajam `DISPLAY`, kurs ved iz jyusu
dorbavērsmu, i Navigatora storpliktuvys reike serverī sasnādz **jyusu** storpliktuvi, i kopiešonai, i īlimšonai,
lai kū atbolsta jyusu terminals.

Vajag:

- **Jyusu datorā**: X serveri. Kotra X11 dorbavērsma jū īvēr; Wayland tū dora XWayland i dola storpliktuvi ar
  Wayland programom.
- **Serverī**: `xclip` (voi `xsel`) i `xauth` (`sudo apt install xclip xauth`, voi `sudo dnf install xclip
  xorg-x11-xauth`), i `X11Forwarding yes` failā `/etc/ssh/sshd_config`, kū lelais daudzums distribucejis jau īstata.
  Puorbaudit ar `sudo sshd -T | grep -i x11forwarding`.

Tod savīnojatīs ar **`-Y`**:

```sh
ssh -Y user@server
```

Pyrmū reizi var byut redzams `/usr/bin/xauth: file /home/user/.Xauthority does not exist`. Tys nav bīstami: `xauth`
izveidoj failu i zinuojums vairs nasuoksīs. Kab puorbaudeitu, voi tys strōdoj:

```sh
echo $DISPLAY                            # something like localhost:10.0
echo hello | xclip -selection clipboard  # then paste on your computer
```

Suocit Navigatoru nu tuos pošys sesijis, ar īslēgtu *Sistemys storpliktuve*. Kab X11 puorsyuteit kotru reizi, kod
savīnojatīs ar itū serveri, pīvīnojit itū pi `~/.ssh/config` sovā datorā:

```
Host server
    ForwardX11 yes
    ForwardX11Trusted yes
```

Kū zynuot:

- **Drūšeiba.** `-Y` īdūd serverim jyusu X sesijis uzticeibu: programa tī, voi kotrs ar root tī, var lasēt jyusu
  taustiņu spīdīnus, ekrānu i storpliktuvi, kamēr esat savīnuojušīs. Lītojit tū viņ ar serverim, kuram uzticat.
  Vīnkuoršais `-X` ogruobež serveri, bet ogruobežuojums var nūlīgt ari `xclip` lasēt jyusu storpliktuvi, tai ka īlimšona
  var nastrōduot.
- **Īlimšonai ir mozs aizkaveigums.** Kotra Navigatora īlimšona paleidž `xclip` serverī, kurs atnas jyusu storpliktuvi pa
  tūklu. Daži simti milisekunžu internetā ir normali. Jyusu terminala īlimšonys tausteņs izvairos nu itō cela.
  Ja atnaksona ilgst ilguok par 2 sekundem, Navigators atsoka i īlimej sovu pādejū kopeju.
- **Kopeja var pazust, kod atvīnojatīs.** `xclip` turpynoj dūt kopāto tekstu nu servera, tūlab īlimejit tū kaut kur sovā
  datorā, pyrma nakai izīt, ja jums tū pēc tam vajag.

### tmux voi screen

**tmux** īkšā leidzit tmux puorsyuteit OSC 52 kopiešonys lyugumus iz jyusu terminalu, pīvīnojūt itū pi `~/.tmux.conf`:

```
set -g set-clipboard on
```

X11 puorsyuteišona tmux strōdoj, ja tmux sesija ir suokta nu ssh sesijis ar puorsyuteišonu. Agrōk izveidota sesija voi
atkon pīsaisteita nu jauna savīnuojuma patur veco `DISPLAY`. Palaidit tī `export DISPLAY=...` ar jauno vārteibu voi
suocit Navigatoru jaunā tmux lūgā.

Ja terminals izdruka nasaprūtamu tekstu, kod kopejat, varat izslēgt terminala celu, suokūt Navigatoru ar
`NAVKIT_CLIPBOARD=off nav`.

## Problemu risynuošona

**Kopēt nikuo nadora, voi teksts neataiet iz cytom programom.**
Storpliktuvys reikys nav instaletys, i jyusu terminals ignorej Navigatora lyugumu. Instaleit `xclip` voi `wl-clipboard`
(sk. [Strauja suokšona](#strauja-suokšona)).

**Īlimēt īlimej vacu tekstu, a na tū, kū tikko kopēju cytā programā.**
Navigators navarēja nūlasēt dorbavērsmys storpliktuvi i lītuoja sovu pādejū kopeju. Instaleit storpliktuvys reiki.
Ghostty varat ari īstateit `clipboard-read = allow`. Da tam lītojit sova terminala īlimšonys taustinu (Ctrl+Shift+V).

**Shift+Ins īlimej cytu tekstu, na tū pošu, kū Ctrl+V.**
Jyusu terminals pajēmja Shift+Ins i īlimēja *primaru atlasi* (pādejū tekstu, kuru jyus izceļat kaut kur), na storpliktuvi.
Ghostty atsaisteit tū, kai paruodeits agrōk. xfce4-terminal i GNOME Terminal lītojit Ctrl+V.

**Tausteņs nikuo nadora.**
Jyusu terminals voi dorbavērsma, vaiga, patur itū taustinu. Nu Navigatora pirmkoda kopejuma varat radzēt, kas tīši
atnuok:

```sh
./venv/bin/python tools/keyprobe.py
```

Nūspīdit taustinu. Ja nikas nateik izdruktāts, terminals jū paturēja. Lai izītu, divreiz nūspīdit `q`. Lītojit cytu nu
augšā uzskaitīto taustinu voi pīsaisteit sovu (nuokamajā nūdaļā).

**Ar ssh kopāts teksts nikod nanūnuok iz mana datora.**
Serverim nav dorbavērsmys, i jyusu vītejais terminals ignorej OSC 52. Lītojit X11 puorsyuteišonu (`ssh -Y`) voi terminalu,
kurs atbolsta OSC 52; sk. [Attuoluos serverī ar ssh](#attuoluos-serverī-ar-ssh).

**Ar ssh īlimšona aizņam kaidu laiku.**
Ar X11 puorsyuteišonu kotra īlimšona atnas jyusu storpliktuvi pa tūklu. Tekstam nu sova datora lītojit sova terminala
īlimšonys taustinu (Ctrl+Shift+V); tam itō cela nav vajadzeigs.

**Vīnā terminalī strōdoj, cytā nā.**
Tys ir gaideits. Puorbaudit tū terminalu [Terminalu pīzeimēs](#terminalu-pīzeimes).

## Taustinu maiņa

Kotrs tausteņs ir jyusu pošu: mainit tūs *Īstatejumi > Konfiguraceja > Taustenu pīsaiste* voi failā
`~/.config/navigator/keybindings.ini`. Komandai var byut vairoki taustini, atdalāti ar komatim:

```ini
clipboard_cut = shift+delete, ctrl+x, ctrl+alt+x
clipboard_copy = ctrl+insert, ctrl+c, ctrl+alt+c
clipboard_paste = shift+insert, ctrl+v, ctrl+alt+v
```

Tausteņs var peikt viņ vīnai komandai tymā pošā vītā. Kab dūtu Ctrl+C kaut kam cytam redaktorā, pyrma tam atjemit jū
nu `clipboard_copy`.

Navigators raksta failu ar vysom nūklusiejuma vārteibom, kod pyrmū reizi suocas, i patur tū, kas tī ir ierakstāts. Ja jyusu
fails ir vacuoks nakai nūklusiejumu maiņa, tys patur jyusu vecūs taustinus. Izaleseit komandu dialogā Taustenu pīsaiste
i spīdit **Nūklusāts**, kab sajemtu jaunūs.
