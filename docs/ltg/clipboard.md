# Kopiešona i īlimšona Navigatorī

Kopiešona i īlimšona terminala programā ir mozuok vīnkuorša, nakai izaskotās. Navigatoram nav sova lūga, tūlab tys
navar tīši runuot ar jiusu dorbavērsmys storpliktuvi, kai tū var grafiskys programys redaktors. Tam ir divi vīdi, kai jū
sasnīgt:

- **Moza storpliktuvys reike**, instaleta jiusu datorā (`xclip` voi `xsel` X11, `wl-clipboard` Wayland). Navigators
  dūd tekstu reikam, a reike nūlīk jū storpliktuvē. Tys ir drūšais vīds.
- **Jiusu terminals.** Navigators var lyugt terminalam nūlikt tekstu storpliktuvē voi nūlaseit jū atpakaļ. Daži terminali tū
  dora, daži pyrma tam jiusu vaicoj, a daži lyugumu vysā navāra.

Par tū terminali sovom vajadzeibom patur dažus taustenus, tai ka tausteņs, kurs vīnā terminalī kopej, cytā var nikod
nasasnīgt Navigatoru. Itymā pamuokā ir paskaidruots, kas kur struodoj i kai vysu īrekteit, kab vyss vīnkuorši dorbuotūs.

## Strauja suokšona

1. **Instaleit storpliktuvys reiki.** Izasynuot, kuru dorbavērsmys sesiju lītojit:

   ```sh
   echo $XDG_SESSION_TYPE
   ```

   Tod instaleit jai paredzātū reiki:

   | Sesija    | Debian, Ubuntu, Mint          | Fedora                         |
   |-----------|-------------------------------|--------------------------------|
   | `x11`     | `sudo apt install xclip`      | `sudo dnf install xclip`       |
   | `wayland` | `sudo apt install wl-clipboard` | `sudo dnf install wl-clipboard` |

   `xsel` struodoj tai pat, kai `xclip`; vajag viņ vīnu nu jūs.

2. **Redaktorā lītojit Ctrl+C, Ctrl+X i Ctrl+V.** Jī dorbojās vysūs terminalūs, kuri vēļ puorbaudeiti.

3. **Ka lītojit Ghostty**, pīvīnojit itūs rindys pi `~/.config/ghostty/config` (voi `config.ghostty`) i puorstartejit
   Ghostty:

   ```
   keybind = ctrl+insert=unbind
   keybind = shift+insert=unbind
   ```

Tys ir vyss, kū vajag lelajam daudzumam cylvāku. Itymā pamuokys atlykums ir detaļys par tū. Navigatoru
dorbynojit serverī ar ssh? Sk. [Attuoluos serverī ar ssh](#attuoluos-serverī-ar-ssh).

## Tausteni

Tausteni atkorīgi nu tuo, kur jius esat Navigatorī.

### Redaktorā (F4)

| Kū dareit                                  | Kū spīst                            |
|--------------------------------------------|-------------------------------------|
| Kopēt                                      | **Ctrl+C**, Ctrl+Ins voi Ctrl+Alt+C |
| Izgrīzt                                    | **Ctrl+X**, Shift+Del voi Ctrl+Alt+X |
| Īlimēt                                     | **Ctrl+V**, Shift+Ins voi Ctrl+Alt+V |
| Dzēst atzeimuotū bloku bez kopiešonys      | Ctrl+Del                            |

Vysi četri ir ari izvieļnis *Redaktors* augšā (izvieļnis joslā, kamār redaktors ir aktivs).

Kopēt i Izgrīzt struodoj ar atzeimuotū bloku. Kab atzeimuotu bloku, turit Shift, puorvītojūt kursoru, voi vylkit ar
peli.

Ir tryus taustenu kuopys, jo nikuo vīna kuopa nadorbojās vysur:

- **Ctrl+Ins / Shift+Del / Shift+Ins** ir oriģinalī DOS Navigator tausteni. Daži terminali patur Ctrl+Ins i Shift+Ins
  sev (sk. [Terminalu pīzeimes](#terminalu-pīzeimes)).
- **Ctrl+C / Ctrl+X / Ctrl+V** ir tausteni, kurus lītoj vysys cytys programys.
- **Ctrl+Alt+C / Ctrl+Alt+X / Ctrl+Alt+V** ir rezerves kuopa, ka jiusu terminals voi dorbavērsma jam cytys divys.

> **Nu DOS Navigator?** Juo redaktorā Ctrl+C, Ctrl+X i Ctrl+V beja lopys iz prīkšu, kursors iz zamu i īsprīžšonys/
> puorraksteišonys puorslēgs (WordStar tausteni). Navigators tūs lītoj storpliktuvei. PgDn, Down i Ins tuos dorbus dora
> kai agruok. Cytys WordStar taustenu kuopys (Ctrl+K…, Ctrl+Q…, Ctrl+E, Ctrl+S i tai tuoļuok) piec nūklusiejuma ari nav
> pīsaisteitys; īladuojit `keybindings_wordstar.ini` nu *Īstatejumi > Konfiguraceja > Taustenu pīsaiste > Īladuot...*,
> kab tūs atgrīztu, voi `keybindings_dn151.ini`, kab ari DN Ctrl+C/X/V atgrīztu.

### Dialogu īvodrindys i komandrinda

| Kū dareit | Kū spīst                                                                                             |
|-----------|------------------------------------------------------------------------------------------------------|
| Kopēt     | Ctrl+Ins: kopej atlasi, voi vysu rindu, ka nikas nav atlaseits. Ctrl+C kopej atlasi.                |
| Izgrīzt   | Shift+Del                                                                                            |
| Īlimēt    | Shift+Ins voi Ctrl+V                                                                                 |

Kab atlaseitu tekstu rindā, turit Shift i puorvītojit kursoru, voi vylkit ar peli.

Komandrindā zam paneļim **Ctrl+E i Ctrl+X īt atpakaļ i iz prīkšu pa komandu vāsturi**, tūlab Ctrl+X tī naizgrīž.

### Konsulē (Ctrl+O)

Atlaseit tekstu, vylkūt ar peli, voi dubultklikšķynojit iz vuorda. Tod:

| Kū dareit | Kū spīst                                                                |
|-----------|-------------------------------------------------------------------------|
| Kopēt     | Ctrl+Ins, voi Ctrl+C, kod nikuo programa nadorbojās                     |
| Īlimēt    | Jiusu terminala pošu īlimšonys tausteņs (parostai Ctrl+Shift+V), voi vydyuka klikšķs |

Kod konsulē dorbojās programa, Ctrl+C aizīt iz itū programu (parostai, kab jū apstuotu), kai i vajag. Teksts, kuru
īlimējat, aizīt ari iz dorbojūšū programu.

### Cyti kopiešonys vīdi

- **Kalkulators**: poga *Kopēt* (Classic) i *Kalkulators > Kopēt* (kotra seja) nūlīk rezultatu storpliktuvē.
- **Ekrana tvārējs** (Alt+Shift+Ins): puorvītojit i izmaineit apgabalu ar bulteņu taustenim i Shift+bulteņim, tod spīdit
  Enter, kab kopātu itū ekrana daļu kai tekstu -- voi izvylkit apgabalu ar peli, i tys teik kopāts, kod atlaižat.
  Esc voi lobuo klikšķs puorīt prom bez kopiešonys.
- **Kolonys summa** (Alt+Ins redaktorā, ar vertikalim blokim): saskaita skaitļus atzeimuotajā kolonā i nūlīk
  kūpsummu storpliktuvē.

## Pele i primaruo atlase

Linuxā faktiski ir divejis storpliktuvis:

- **storpliktuve**, kuru pyld Kopēt i nu kuras lasa Īlimēt;
- **primaruo atlase**, kuru pyld pat teksta atlaseišona i kuru īlimej ar vydyuko pelis pogu.

Navigators sekoj tai pat sapratnei. Kod redaktorā, konsulē voi īvodrindā jius izavylkat tekstu, tys kļyust par primaru
atlasi, a **vydyuka klikšķs** īlimej primaru atlasi. **Dubultklikšķs** atlasa vuordu.

Tai ka Navigators pats lītoj peli, jiusu terminala pošu pelis atlase tī nav pīejama, kamār Navigators struodoj. Kab tū
tūmār lītuotu (atlaseitu tekstu terminala vīdā voi attaiseitu juo lobuo klikšķa izvieļni), **turit Shift**, vylkūt voi
klikšķynojūt. Tys dorbojās lelajā daļā terminalu.

## Jyusu terminala pošu īlimšona

Jiusu terminalam ir sovs īlimšonys tausteņs, parostai **Ctrl+Shift+V**, i īraksts Īlimēt juo izvieļnī. Tū īlimšonu dora
terminals: tys rakstoj dorbavērsmys storpliktuvis saturu Navigatorī, kai jius tū byutu rakstejuši. Tys struodoj
naatkorīgi nu Navigatora īstatejumim i tuo, voi storpliktuvys reike ir instaleta.

Tūlab teksta īlimšona nu cytys programys var struoduot lobi, kamār kopiešona *nu* Navigatora nā: pyrmū vārsmi dora
terminals, ūtrū -- Navigators.

## Īstatejums „Sistemys storpliktuve”

**Īstatejumi > Konfiguraceja > Sistemys īstateišona > Sistemys storpliktuve**

- **Īslāgts** (nūklusiejums): Kopēt nūlīk tekstu jiusu dorbavērsmys storpliktuvē, tai ka cytys programys var tū īlimēt,
  a Īlimēt lasa dorbavērsmys storpliktuvi.
- **Izslāgts**: Navigators patur sovu privatū storpliktuvi, kai DOS Navigator. Nikas, kū kopejat, naīt uorā nu
  Navigatora. Jiusu terminala pošu īlimšona (Ctrl+Shift+V) vysod atnas tū, kas ir dorbavērsmys storpliktuvē.

Navigators vysod patur sovu kopeju pādejam kopātajam, lai kai itys ir īstateits.

## Terminalu pīzeimes

Daži terminali patur taustenus sev, pyrma nakai Navigators jūs radz, i atsaškir tymā, voi atļaun programai lītuot
storpliktuvi.

| Terminals                                 | Patur sev                                     | Atļaun Navigatoram lītuot storpliktuvi | Kū dareit                                |
|-------------------------------------------|-----------------------------------------------|----------------------------------|------------------------------------------|
| **Ghostty**                               | Ctrl+Ins, Shift+Ins, Shift+PgUp/PgDn/Home/End | Kopēt: jā. Īlimēt: pyrma tam vaicoj | Atsaisteit taustenus (zam)              |
| **xfce4-terminal, GNOME Terminal, Tilix** | Ctrl+Ins, Shift+Ins (navar maineit)           | Nā                               | Instaleit storpliktuvys reiki; lītojit Ctrl+C/X/V |
| **PyCharm i cyti JetBrains terminali**    | –                                             | Nā                               | Instaleit storpliktuvys reiki            |

### Ghostty

Piec nūklusiejuma Ghostty lītoj **Ctrl+Ins**, kab kopātu sovu atlasi, i **Shift+Ins**, kab īlimātu primaru atlasi, tai ka
itī tausteni nikod nasasnīdz Navigatoru. Tys lītoj ari Shift+PgUp, Shift+PgDn, Shift+Home i Shift+End ritynuošonai,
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

Jius vēļ varat kopēt i īlimēt pošā Ghostty ar Ctrl+Shift+C i Ctrl+Shift+V.

Ghostty vaicoj atļauju, pyrma nakai programa dreikst *laseit* storpliktuvi. Ka storpliktuvys reikys nav instaletys, Navigators
nagaida jiusu atbiļdi i īlimej sovu pādejū kopeju. Kab Navigators varātu laseit storpliktuvi bez vaicuošonys, pīvīnojit:

```
clipboard-read = allow
```

Kab radzātu, kuri tausteni Ghostty ir pīsaisteiti, palaidit `ghostty +list-keybinds --default`.

### xfce4-terminal, GNOME Terminal, Tilix

Itī terminali vysi ir veiduoti ar vīnu biblioteku (VTE), kura pate apstruodoj **Ctrl+Ins** (kopēt) i **Shift+Ins** (īlimēt
primaru atlasi). Nav īstatejuma, kab itūs taustenus atdūtu, tūlab lītojit **Ctrl+C / Ctrl+X / Ctrl+V** (voi
Ctrl+Alt+C / X / V).

Jī ari ignorej programys lyugumus lītuot storpliktuvi, tai ka **storpliktuvys reike ir vajadzeiga**, kab kopātu nu
Navigatora.

**xfce4-terminal** ari attaisit *Edit > Preferences > Advanced* i īslēdzit **Disable all menu access keys** i
**Disable menu shortcut key**. Cytaiž terminals attaisa sovys izvieļnis pa Alt+E, Alt+F, Alt+V, Alt+T, Alt+B, Alt+H i F10,
kuras lītoj Navigators. Tam nikuo nav kūpeiga ar storpliktuvi, bet tys ir nuokamais, ar kū jius sasadurat.

### PyCharm i cyti JetBrains IDE

Īvītuotais terminals ignorej programys lyugumus lītuot storpliktuvi, tūlab instaleit storpliktuvys reiki. Ar izslāgtu
*Sistemys storpliktuve* kopiešona i īlimšona Navigatora īkšā struodoj bez tuos.

## Bez storpliktuvys reikys

Navigators struodoj ari bez instaletys storpliktuvys reikys:

- Kopiešona i īlimšona **Navigatora īkšā** struodoj. Kod dorbavērsmys storpliktuvi navar nūlaseit, Navigators īlimej
  sovu pādejū kopeju. Pyrmū reizi, kod tys nūteik, ziņuojums īdūd instaleit storpliktuvys reiki.
- Kopiešona **nu Navigatora** cytom programom struodoj viņ tod, ka jiusu terminals pījam lyugumu (Ghostty pījam;
  xfce4-terminal, GNOME Terminal i PyCharm nā).
- Īlimšona **Navigatorī** nu cytom programom vysod struodoj ar jiusu terminala pošu īlimšonys taustenu (Ctrl+Shift+V).

Klaida ir tymā, ka Navigatora Īlimēt tod var īlimēt tū, kū *jius pādejū reizi kopējot Navigatorī*, a na tū, kū jius
kopējot cytā programā piec tam.

## Attuoluos serverī ar ssh

Kod jius dorbynojat Navigatoru cytā mašinā ar ssh, Navigators struodoj *tī*, bet storpliktuve, kuras jius gribit, ir
*jiusu* datorā. Storpliktuvys reike serverī pate nikuo nasaškēr: serverim nav dorbavērsmys, tūlab `xclip` tī navar kur
nūlikt tekstu. Ir tryus vīdi, kai šū spraugu puorsaitēt, i varat lītuot vairokus.

**Kopiešona i īlimšona Navigatora īkšā vysod struodoj**, lai kū jius īrektejat. Kod jiusu datora storpliktuvi navar
sasnīgt, Navigators īlimej sovu pādejū kopeju.

### Īlimšona: jyusu terminala īlimšonys tausteņs

Jiusu terminala pošu īlimšona (parostai **Ctrl+Shift+V**, voi juo izvieļnis) rakstoj jiusu vītejū storpliktuvi ssh sesijā.
Tai nikuo nav jūīrekteis i tys ir ātruokais vīds, kai īnest tekstu nu sova datora, jo nikuo nav jūsyuta atpakaļ, kab tū
nūlaseitu. Navigatora pošu Īlimēt tausteni ir vajadzeigi viņ tekstam, kuru jius kopējot Navigatorī.

### Kopiešona: jyusu terminals (OSC 52)

Navigators lyudz jiusu vītejū terminalu nūlikt kopātū tekstu jiusu storpliktuvē, lītojūt terminala īspēju, kuru sauc
OSC 52. Lyugums īt pa ssh savīnuojumu kai kotra cyta izvade, tūlab serverī nikuo nav jūīrekteis. Voi tys struodoj,
atkorīgs nu jiusu **vītejuo** terminala:

| Terminals                                 | Kopiešona uorā                                    |
|-------------------------------------------|--------------------------------------------------|
| Ghostty, WezTerm, foot                    | Struodoj                                          |
| kitty                                     | Struodoj (`clipboard_control` juoļaun `write-clipboard`, kai tys ir piec nūklusiejuma) |
| Alacritty                                 | Struodoj (`osc52` sadaļā `[terminal]` nadreikst byut `Disabled`) |
| xfce4-terminal, GNOME Terminal, Tilix     | Natyur; lītojit X11 puorsyuteišonu (zam)         |
| PyCharm i cyti JetBrains terminali        | Natyur                                           |

Kab puorbaudeitu sovu terminalu bez Navigatora, palaidit itū komandu serverī i tod īlimejit sovā datorā:

```sh
printf '\e]52;c;%s\a' "$(printf hello | base64)"
```

Ka `hello` atnuok, kopiešona nu Navigatora ari struoduos. Ka nā, jiusu terminals ignorej OSC 52.

OSC 52 var ari *laseit* storpliktuvi, bet lelais daudzums terminalu atsoka voi pyrma tam vaicoj, tūlab īlimšonai
lītojit terminala īlimšonys taustenu.

### Obejīm vīdim: X11 puorsyuteišona

ssh var puorsyuteit X11 savīnuojumus nu servera atpakaļ iz jiusu datoru. Tod serveris sajam `DISPLAY`, kurs ved iz jiusu
dorbavērsmu, i Navigatora storpliktuvys reike serverī sasnīdz **jiusu** storpliktuvi, i kopiešonai, i īlimšonai,
lai kū atbolsta jiusu terminals.

Vajag:

- **Jiusu datorā**: X serveri. Kotra X11 dorbavērsma jū īvēr; Wayland tū dora XWayland i dola storpliktuvi ar
  Wayland programom.
- **Serverī**: `xclip` (voi `xsel`) i `xauth` (`sudo apt install xclip xauth`, voi `sudo dnf install xclip
  xorg-x11-xauth`), i `X11Forwarding yes` failā `/etc/ssh/sshd_config`, kū lelais daudzums distribucejis jau īstata.
  Puorbaudit ar `sudo sshd -T | grep -i x11forwarding`.

Tod savīnojatīs ar **`-Y`**:

```sh
ssh -Y user@server
```

Pyrmū reizi var byut radzams `/usr/bin/xauth: file /home/user/.Xauthority does not exist`. Tys nav bīstami: `xauth`
izveidoj failu i ziņuojums vairs nasuoksīs. Kab puorbaudeitu, voi tys struodoj:

```sh
echo $DISPLAY                            # something like localhost:10.0
echo hello | xclip -selection clipboard  # then paste on your computer
```

Suocit Navigatoru nu tuos pošys sesijis, ar īslāgtu *Sistemys storpliktuve*. Kab X11 puorsyuteit kotru reizi, kod
savīnojatīs ar itū serveri, pīvīnojit itū pi `~/.ssh/config` sovā datorā:

```
Host server
    ForwardX11 yes
    ForwardX11Trusted yes
```

Kū zynuot:

- **Drūšeiba.** `-Y` īdūd serverim jiusu X sesijis uzticeibu: programa tī, voi kotrs ar root tī, var laseit jiusu
  tausteņu spīdīnus, ekranu i storpliktuvi, kamār esat savīnuojušīs. Lītojit tū viņ ar serverim, kuram uzticat.
  Vīnkuoršais `-X` ogruobež serveri, bet ogruobežuojums var nūlīgt ari `xclip` laseit jiusu storpliktuvi, tai ka īlimšona
  var nastruoduot.
- **Īlimšonai ir mozs aizkaveigums.** Kotra Navigatora īlimšona paleidž `xclip` serverī, kurs atnas jiusu storpliktuvi pa
  tūklu. Daži simti milisekunžu internetā ir normali. Jiusu terminala īlimšonys tausteņs izvairos nu ituo ceļa.
  Ka atnaksona ilgst ilguok par 2 sekundem, Navigators atsoka i īlimej sovu pādejū kopeju.
- **Kopeja var pazust, kod atvīnojatīs.** `xclip` turpynoj dūt kopātū tekstu nu servera, tūlab īlimejit tū kaut kur sovā
  datorā, pyrma nakai izīt, ka jums tū piec tam vajag.

### tmux voi screen

**tmux** īkšā leidzit tmux puorsyuteit OSC 52 kopiešonys lyugumus iz jiusu terminalu, pīvīnojūt itū pi `~/.tmux.conf`:

```
set -g set-clipboard on
```

X11 puorsyuteišona tmux struodoj, ka tmux sesija ir suokta nu ssh sesijis ar puorsyuteišonu. Agruok izveiduota sesija voi
atkon pīsaisteita nu jauna savīnuojuma patur vacū `DISPLAY`. Palaidit tī `export DISPLAY=...` ar jaunū vierteibu voi
suocit Navigatoru jaunā tmux lūgā.

Ka terminals izdruka nasaprūtamu tekstu, kod kopejat, varat izslēgt terminala ceļu, suokūt Navigatoru ar
`NAVKIT_CLIPBOARD=off nav`.

## Problemu risynuošona

**Kopēt nikuo nadora, voi teksts naaizīt iz cytom programom.**
Storpliktuvys reikys nav instaletys, i jiusu terminals ignorej Navigatora lyugumu. Instaleit `xclip` voi `wl-clipboard`
(sk. [Strauja suokšona](#strauja-suokšona)).

**Īlimēt īlimej vacu tekstu, a na tū, kū tikko kopēju cytā programā.**
Navigators navarēja nūlaseit dorbavērsmys storpliktuvi i lītuoja sovu pādejū kopeju. Instaleit storpliktuvys reiki.
Ghostty varat ari īstateit `clipboard-read = allow`. Da tam lītojit sova terminala īlimšonys taustenu (Ctrl+Shift+V).

**Shift+Ins īlimej cytu tekstu, na tū pošu, kū Ctrl+V.**
Jiusu terminals pajēme Shift+Ins i īlimēja *primaru atlasi* (pādejū tekstu, kuru jius izceļat kaut kur), na storpliktuvi.
Ghostty atsaistit tū, kai paruodeits agruok. xfce4-terminal i GNOME Terminal lītojit Ctrl+V.

**Tausteņs nikuo nadora.**
Jiusu terminals voi dorbavērsma, varbyut, patur itū taustenu. Nu Navigatora pyrmkoda kopejuma varat radzēt, kas tīši
atnuok:

```sh
./venv/bin/python tools/keyprobe.py
```

Nūspīdit taustenu. Ka nikas nateik izdruktāts, terminals jū paturēja. Kab izītu, divreiz nūspīdit `q`. Lītojit cytu nu
augšā uzskaiteitū taustenu voi pīsaisteit sovu (nuokamajā nūdaļā).

**Ar ssh kopāts teksts nikod nanūnuok iz mana datora.**
Serverim nav dorbavērsmys, i jiusu vītejais terminals ignorej OSC 52. Lītojit X11 puorsyuteišonu (`ssh -Y`) voi terminalu,
kurs atbolsta OSC 52; sk. [Attuoluos serverī ar ssh](#attuoluos-serverī-ar-ssh).

**Ar ssh īlimšona aizņam kaidu laiku.**
Ar X11 puorsyuteišonu kotra īlimšona atnas jiusu storpliktuvi pa tūklu. Tekstam nu sova datora lītojit sova terminala
īlimšonys taustenu (Ctrl+Shift+V); tam ituo ceļa nav vajadzeigs.

**Vīnā terminalī struodoj, cytā nā.**
Tys ir gaideits. Puorbaudit tū terminalu [Terminalu pīzeimēs](#terminalu-pīzeimes).

## Taustenu maiņa

Kotrs tausteņs ir jiusu pošu: mainit tūs *Īstatejumi > Konfiguraceja > Taustenu pīsaiste* voi failā
`~/.config/navigator/keybindings.ini`. Komandai var byut vairoki tausteni, atdalāti ar komatim:

```ini
clipboard_cut = shift+delete, ctrl+x, ctrl+alt+x
clipboard_copy = ctrl+insert, ctrl+c, ctrl+alt+c
clipboard_paste = shift+insert, ctrl+v, ctrl+alt+v
```

Tausteņs var pīdarēt viņ vīnai komandai tymā pošā vītā. Kab dūtu Ctrl+C kaut kam cytam redaktorā, pyrma tam atjemit jū
nu `clipboard_copy`.

Navigators raksta failu ar vysom nūklusiejuma vierteibom, kod pyrmū reizi suocās, i patur tū, kas tī ir īraksteits. Ka jiusu
fails ir vacuoks nakai nūklusiejumu maiņa, tys patur jiusu vacūs taustenus. Izavielejit komandu dialogā Taustenu pīsaiste
i spīdit **Nūklusāts**, kab sajemtu jaunūs.
