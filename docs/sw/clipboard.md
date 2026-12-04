# Kunakili na kubandika katika Navigator

Kunakili na kubandika ndani ya programu ya terminal si rahisi kama inavyoonekana. Navigator haimiliki dirisha, kwa
hiyo haiwezi kuzungumza moja kwa moja na ubao wa kunakili wa eneo-kazi lako kama kihariri cha michoro kinavyoweza.
Ina njia mbili za kuufikia:

- **Zana ndogo ya ubao wa kunakili** iliyosakinishwa kwenye kompyuta yako (`xclip` au `xsel` kwenye X11,
  `wl-clipboard` kwenye Wayland). Navigator huipa zana maandishi, na zana huyaweka kwenye ubao wa kunakili. Hii ndiyo
  njia ya kuaminika.
- **Terminal yako.** Navigator inaweza kuiomba terminal iweke maandishi kwenye ubao wa kunakili, au iyasome tena.
  Baadhi ya terminal hufanya hivi, baadhi hukuuliza kwanza, na baadhi hupuuza ombi kabisa.

Zaidi ya hayo, terminal huweka funguo fulani kwa matumizi yake yenyewe, kwa hiyo kitufe kinachonakili kwenye terminal
moja huenda kisifike kamwe kwa Navigator kwenye nyingine. Mwongozo huu unaeleza kinachofanya kazi wapi, na jinsi ya
kusanidi ili kila kitu kifanye kazi tu.

## Kuanza haraka

1. **Sakinisha zana ya ubao wa kunakili.** Jua ni aina gani ya kikao cha eneo-kazi unachotumia:

   ```sh
   echo $XDG_SESSION_TYPE
   ```

   Kisha sakinisha zana yake:

   | Kikao     | Debian, Ubuntu, Mint          | Fedora                         |
   |-----------|-------------------------------|--------------------------------|
   | `x11`     | `sudo apt install xclip`      | `sudo dnf install xclip`       |
   | `wayland` | `sudo apt install wl-clipboard` | `sudo dnf install wl-clipboard` |

   `xsel` hufanya kazi vizuri kama `xclip`; unahitaji moja tu kati yake.

2. **Kwenye kihariri, tumia Ctrl+C, Ctrl+X na Ctrl+V.** Zinafanya kazi katika kila terminal iliyojaribiwa hadi sasa.

3. **Ikiwa unatumia Ghostty**, ongeza mistari hii kwenye `~/.config/ghostty/config` (au `config.ghostty`) na uanzishe
   Ghostty upya:

   ```
   keybind = ctrl+insert=unbind
   keybind = shift+insert=unbind
   ```

Hicho ndicho watu wengi wanachohitaji. Sehemu iliyobaki ya mwongozo huu ni maelezo yaliyo nyuma yake. Unaendesha
Navigator kwenye seva kupitia ssh? Tazama [Kwenye seva ya mbali kupitia ssh](#kwenye-seva-ya-mbali-kupitia-ssh).

## Funguo

Funguo hutegemea mahali ulipo ndani ya Navigator.

### Kwenye kihariri (F4)

| Ili               | Bonyeza                             |
|-------------------|-------------------------------------|
| Kunakili          | **Ctrl+C**, Ctrl+Ins au Ctrl+Alt+C  |
| Kukata            | **Ctrl+X**, Shift+Del au Ctrl+Alt+X |
| Kubandika         | **Ctrl+V**, Shift+Ins au Ctrl+Alt+V |
| Kufuta kipande kilichowekwa alama bila kukinakili | Ctrl+Del |

Zote nne pia ziko juu ya menyu ya **Kihariri** (kwenye upau wa menyu wakati kihariri kiko hai).

Kunakili na Kukata hufanya kazi kwenye kipande kilichowekwa alama. Ili kuweka alama kwenye kipande, shikilia Shift
ukihamisha kielekezi, au buruta kwa kipanya.

Kuna seti tatu za funguo kwa sababu hakuna seti moja inayofanya kazi kila mahali:

- **Ctrl+Ins / Shift+Del / Shift+Ins** ni funguo asilia za DOS Navigator. Baadhi ya terminal huweka Ctrl+Ins na
  Shift+Ins kwa ajili yake (tazama [Maelezo ya terminal](#maelezo-ya-terminal)).
- **Ctrl+C / Ctrl+X / Ctrl+V** ni funguo ambazo kila programu nyingine hutumia.
- **Ctrl+Alt+C / Ctrl+Alt+X / Ctrl+Alt+V** ni seti ya akiba, endapo terminal au eneo-kazi lako litachukua zile mbili
  nyingine.

> **Unatoka DOS Navigator?** Kihariri chake kilitumia Ctrl+C, Ctrl+X na Ctrl+V kwa Page Down, kielekezi chini na
> kubadili kuingiza/kuandikia juu (funguo za WordStar). Navigator inazitumia kwa ubao wa kunakili badala yake. PgDn,
> Down na Ins bado hufanya kazi hizo. Funguo nyingine za WordStar (Ctrl+K..., Ctrl+Q..., Ctrl+E, Ctrl+S na kadhalika)
> pia hazijafungwa kwa chaguo-msingi; pakia `keybindings_wordstar.ini` kutoka *Chaguo > Usanidi > Njia za mkato >
> Pakia* ili kuzirudisha, au `keybindings_dn151.ini` ili kupata pia Ctrl+C/X/V za DN.

### Kwenye mistari ya ingizo ya kisanduku cha mazungumzo na kwenye mstari wa amri

| Ili       | Bonyeza                                                                                              |
|-----------|------------------------------------------------------------------------------------------------------|
| Kunakili  | Ctrl+Ins: hunakili uteuzi, au mstari mzima ikiwa hakuna kilichochaguliwa. Ctrl+C hunakili uteuzi.    |
| Kukata    | Shift+Del                                                                                            |
| Kubandika | Shift+Ins au Ctrl+V                                                                                  |

Ili kuchagua maandishi kwenye mstari, shikilia Shift ukihamisha kielekezi, au buruta kwa kipanya.

Kwenye mstari wa amri chini ya paneli, **Ctrl+E na Ctrl+X hurudi nyuma na mbele kwenye historia ya amri**, kwa hiyo
Ctrl+X haikati huko.

### Kwenye kiweko (Ctrl+O)

Chagua maandishi kwa kuburuta kwa kipanya, au bofya mara mbili neno. Kisha:

| Ili       | Bonyeza                                                                         |
|-----------|---------------------------------------------------------------------------------|
| Kunakili  | Ctrl+Ins, au Ctrl+C wakati hakuna programu inayoendeshwa                        |
| Kubandika | Kitufe cha terminal yako cha kubandika (kwa kawaida Ctrl+Shift+V), au kubofya katikati |

Programu inapoendeshwa kwenye kiweko, Ctrl+C huenda kwa programu hiyo (kwa kawaida kuisimamisha), kama unavyotarajia.
Maandishi unayobandika pia huenda kwa programu inayoendeshwa.

### Njia nyingine za kunakili

- **Kikokotoo**: kitufe cha *Nakili* (Classic) na *Kikokotoo > Nakili* (kila sura) huweka matokeo kwenye ubao wa
  kunakili.
- **Nasa skrini** (Alt+Shift+Ins): hamisha na ubadilishe ukubwa wa eneo kwa mishale na Shift+mishale, kisha bonyeza
  Enter ili kunakili sehemu hiyo ya skrini kama maandishi -- au buruta eneo kwa kipanya, nalo hunakiliwa ukiachia. Esc
  au kubofya kulia huondoka bila kunakili.
- **Jumla ya safu wima** (Alt+Ins kwenye kihariri, vipande vya wima vikiwa vimewashwa): huongeza namba zilizo
  kwenye safu wima iliyowekwa alama na kuweka jumla kwenye ubao wa kunakili.

## Kipanya na uteuzi msingi

Kwenye Linux kuna mbao mbili za kunakili kwa kweli:

- **ubao wa kunakili**, unaojazwa na Nakili na kusomwa na Bandika;
- **uteuzi msingi**, unaojazwa kwa kuchagua maandishi tu na kubandikwa kwa kitufe cha kati cha kipanya.

Navigator hufuata desturi hiyohiyo. Unapoburuta juu ya maandishi kwenye kihariri, kiweko au mstari wa ingizo,
huwa uteuzi msingi, na **kubofya katikati** hubandika uteuzi msingi. **Kubofya mara mbili** huchagua neno.

Kwa kuwa Navigator hutumia kipanya yenyewe, uteuzi wa kipanya wa terminal yako haupatikani wakati Navigator
inaendeshwa. Ili kuutumia hata hivyo (kuchagua maandishi kwa njia ya terminal, au kufikia menyu yake ya kubofya
kulia), **shikilia Shift** unaposogeza au kubofya. Hilo hufanya kazi katika terminal nyingi.

## Kubandika kwa terminal yako mwenyewe

Terminal yako ina kitufe chake cha kubandika, kwa kawaida **Ctrl+Shift+V**, na kipengee cha Bandika kwenye menyu
yake. Kubandika huko hufanywa na terminal: huandika ubao wa kunakili wa eneo-kazi ndani ya Navigator kana kwamba
umeuandika wewe. Hufanya kazi bila kujali mipangilio ya Navigator na iwe zana ya ubao wa kunakili imesakinishwa au
la.

Ndiyo sababu kubandika maandishi yaliyonakiliwa katika programu nyingine kunaweza kufanya kazi vizuri wakati kunakili
*kutoka* Navigator hakufanyi: mwelekeo wa kwanza ni kazi ya terminal, wa pili ni wa Navigator.

## Mpangilio wa "Tumia ubao wa kunakili wa mfumo"

**Chaguo > Usanidi > Usanidi wa Mfumo > Tumia ubao wa kunakili wa mfumo**

- **Umewashwa** (chaguo-msingi): Nakili huweka maandishi kwenye ubao wa kunakili wa eneo-kazi lako, ili programu
  nyingine ziweze kuyabandika, na Bandika husoma ubao wa kunakili wa eneo-kazi.
- **Umezimwa**: Navigator huweka ubao wake wa kunakili wa faragha, kama DOS Navigator ilivyofanya. Hakuna unachonakili
  kinachoondoka Navigator. Kubandika kwa terminal yako (Ctrl+Shift+V) bado huleta chochote ubao wa kunakili wa
  eneo-kazi unachoshikilia.

Navigator daima huhifadhi nakala yake ya kitu cha mwisho ulichonakili, vyovyote mpangilio huu ulivyo.

## Maelezo ya terminal

Baadhi ya terminal huweka funguo kwa ajili yake kabla Navigator haijaziona, na hutofautiana katika kuruhusu
programu kutumia ubao wa kunakili.

| Terminal                                  | Inachukua kwa ajili yake                      | Inaruhusu Navigator kutumia ubao wa kunakili | Cha kufanya                              |
|-------------------------------------------|-----------------------------------------------|----------------------------------|------------------------------------------|
| **Ghostty**                               | Ctrl+Ins, Shift+Ins, Shift+PgUp/PgDn/Home/End | Kunakili: ndiyo. Kubandika: inakuuliza kwanza | Ondoa funguo (hapa chini)           |
| **xfce4-terminal, GNOME Terminal, Tilix** | Ctrl+Ins, Shift+Ins (haziwezi kubadilishwa)   | Hapana                           | Sakinisha zana ya ubao wa kunakili; tumia Ctrl+C/X/V |
| **PyCharm na terminal nyingine za JetBrains** | –                                         | Hapana                           | Sakinisha zana ya ubao wa kunakili       |

### Ghostty

Kwa chaguo-msingi Ghostty hutumia **Ctrl+Ins** kunakili uteuzi wake yenyewe na **Shift+Ins** kubandika uteuzi
msingi, kwa hiyo funguo hizo hazifiki kamwe kwa Navigator. Pia hutumia Shift+PgUp, Shift+PgDn, Shift+Home na
Shift+End kusogeza, ambazo kihariri kinazihitaji kuweka alama kwenye maandishi. Ongeza hili kwenye faili ya usanidi
ya Ghostty na uanzishe Ghostty upya (funga kila dirisha; kichupo kipya hakitoshi):

```
keybind = ctrl+insert=unbind
keybind = shift+insert=unbind
keybind = shift+page_up=unbind
keybind = shift+page_down=unbind
keybind = shift+home=unbind
keybind = shift+end=unbind
```

Bado unaweza kunakili na kubandika ndani ya Ghostty yenyewe kwa Ctrl+Shift+C na Ctrl+Shift+V.

Ghostty huomba ruhusa kabla programu iweze *kusoma* ubao wa kunakili. Ikiwa huna zana ya ubao wa kunakili
iliyosakinishwa, Navigator haisubiri jibu lako na hubandika nakala yake ya mwisho badala yake. Ili kuiruhusu
Navigator kusoma ubao wa kunakili bila kuuliza, ongeza:

```
clipboard-read = allow
```

Ili kuona ni funguo zipi Ghostty inafunga, endesha `ghostty +list-keybinds --default`.

### xfce4-terminal, GNOME Terminal, Tilix

Terminal hizi zote zimejengwa kwenye maktaba ileile (VTE), inayoshughulikia yenyewe **Ctrl+Ins** (kunakili) na
**Shift+Ins** (kubandika uteuzi msingi). Hakuna mpangilio wa kurudisha funguo hizi, kwa hiyo tumia **Ctrl+C / Ctrl+X
/ Ctrl+V** (au Ctrl+Alt+C / X / V) badala yake.

Pia hupuuza maombi ya programu ya kutumia ubao wa kunakili, kwa hiyo **zana ya ubao wa kunakili inahitajika** ili
kunakili kutoka Navigator.

Katika **xfce4-terminal**, fungua pia *Edit > Preferences > Advanced* na uwashe **Disable all menu access keys** na
**Disable menu shortcut key**. Vinginevyo terminal hufungua menyu zake yenyewe kwa Alt+E, Alt+F, Alt+V, Alt+T,
Alt+B, Alt+H na F10, ambazo Navigator hutumia. Hili halihusiani na ubao wa kunakili, lakini ndilo jambo linalofuata
ungekutana nalo.

### PyCharm na IDE nyingine za JetBrains

Terminal iliyojengewa ndani hupuuza maombi ya programu ya kutumia ubao wa kunakili, kwa hiyo sakinisha zana ya ubao
wa kunakili. Ikiwa *Tumia ubao wa kunakili wa mfumo* imezimwa, kunakili na kubandika ndani ya Navigator hufanya kazi
bila hiyo.

## Bila zana ya ubao wa kunakili

Navigator bado hufanya kazi bila zana ya ubao wa kunakili iliyosakinishwa:

- Kunakili na kubandika **ndani ya Navigator** hufanya kazi. Ubao wa kunakili wa eneo-kazi unaposhindwa kusomwa,
  Navigator hubandika nakala yake ya mwisho. Mara ya kwanza hili linapotokea, ujumbe hupendekeza kusakinisha zana ya
  ubao wa kunakili.
- Kunakili **kutoka Navigator** kwenda programu nyingine hufanya kazi tu ikiwa terminal yako inakubali ombi (Ghostty
  inakubali; xfce4-terminal, GNOME Terminal na PyCharm hazikubali).
- Kubandika **ndani ya Navigator** kutoka programu nyingine daima hufanya kazi kwa kitufe cha terminal yako cha
  kubandika (Ctrl+Shift+V).

Kikwazo ni kwamba Bandika ya Navigator inaweza kisha kubandika *ulichonakili mara ya mwisho katika Navigator*, si
ulichonakili katika programu nyingine tangu hapo.

## Kwenye seva ya mbali kupitia ssh

Unapoendesha Navigator kwenye mashine nyingine kupitia ssh, Navigator huendeshwa *huko*, lakini ubao wa kunakili
unaoutaka uko kwenye kompyuta *yako*. Zana ya ubao wa kunakili kwenye seva haiwezi kusaidia peke yake: seva haina
eneo-kazi, kwa hiyo `xclip` huko haina pa kuweka maandishi. Kuna njia tatu za kuziba pengo hilo, na unaweza kutumia
zaidi ya moja.

**Kunakili na kubandika ndani ya Navigator daima hufanya kazi**, bila kujali unachosanidi. Ubao wa kunakili kwenye
kompyuta yako unaposhindwa kufikiwa, Navigator hubandika nakala yake ya mwisho.

### Kubandika ndani: kitufe cha terminal yako cha kubandika

Kitufe cha terminal yako cha kubandika (kwa kawaida **Ctrl+Shift+V**, au menyu yake) huandika ubao wako wa kunakili
wa ndani kwenye kikao cha ssh. Hakihitaji usanidi na ndiyo njia ya haraka zaidi ya kuleta maandishi kutoka kwenye
kompyuta yako, kwa kuwa hakuna kinachopaswa kusafiri kurudi kuchukua. Funguo za Bandika za Navigator zinahitajika tu
kwa maandishi uliyonakili ndani ya Navigator.

### Kunakili nje: terminal yako (OSC 52)

Navigator huiomba terminal yako ya ndani iweke maandishi yaliyonakiliwa kwenye ubao wako wa kunakili, kwa kutumia
kipengele cha terminal kiitwacho OSC 52. Ombi husafiri chini ya muunganisho wa ssh kama pato lingine lolote, kwa
hiyo halihitaji chochote kwenye seva. Kama linafanya kazi hutegemea terminal yako **ya ndani**:

| Terminal                                  | Kunakili nje                                     |
|-------------------------------------------|--------------------------------------------------|
| Ghostty, WezTerm, foot                    | Inafanya kazi                                    |
| kitty                                     | Inafanya kazi (`clipboard_control` lazima iruhusu `write-clipboard`, kama inavyofanya kwa chaguo-msingi) |
| Alacritty                                 | Inafanya kazi (`osc52` katika `[terminal]` lazima isiwe `Disabled`) |
| xfce4-terminal, GNOME Terminal, Tilix     | Haitumiki; tumia usambazaji wa X11 (hapa chini)  |
| PyCharm na terminal nyingine za JetBrains | Haitumiki                                        |

Ili kujaribu terminal yako bila Navigator, endesha hii kwenye seva kisha ubandike kwenye kompyuta yako:

```sh
printf '\e]52;c;%s\a' "$(printf hello | base64)"
```

Ikiwa `hello` itafika, kunakili kutoka Navigator kunafanya kazi pia. Ikiwa haitafika, terminal yako hupuuza OSC 52.

OSC 52 pia inaweza *kusoma* ubao wa kunakili, lakini terminal nyingi hukataa au kukuuliza kwanza, kwa hiyo kwa
kubandika ndani, tumia kitufe cha terminal cha kubandika.

### Pande zote mbili: usambazaji wa X11

ssh inaweza kubeba miunganisho ya X11 kutoka kwenye seva kurudi kwenye kompyuta yako. Seva kisha hupata `DISPLAY`
inayoongoza kwenye eneo-kazi lako, na zana ya ubao wa kunakili ya Navigator kwenye seva hufikia ubao wa kunakili
**wako**, kwa kunakili na kubandika, bila kujali terminal yako inaunga mkono nini.

Unahitaji:

- **Kwenye kompyuta yako**: seva ya X. Kila eneo-kazi la X11 lina moja; kwenye Wayland, XWayland hufanya kazi hiyo na
  hushiriki ubao wa kunakili na programu za Wayland.
- **Kwenye seva**: `xclip` (au `xsel`) na `xauth` (`sudo apt install xclip xauth`, au `sudo dnf install xclip
  xorg-x11-xauth`), na `X11Forwarding yes` katika `/etc/ssh/sshd_config`, ambayo usambazaji mwingi tayari
  huiweka. Angalia kwa `sudo sshd -T | grep -i x11forwarding`.

Kisha unganisha kwa **`-Y`**:

```sh
ssh -Y user@server
```

Mara ya kwanza, unaweza kuona `/usr/bin/xauth: file /home/user/.Xauthority does not exist`. Hilo halina madhara:
`xauth` huunda faili na ujumbe hautarudi. Ili kuangalia kwamba inafanya kazi:

```sh
echo $DISPLAY                            # something like localhost:10.0
echo hello | xclip -selection clipboard  # then paste on your computer
```

Anzisha Navigator kutoka kwenye kikao hichohicho, ukiwa na *Tumia ubao wa kunakili wa mfumo* imewashwa. Ili kusambaza
X11 kila unapounganisha kwenye seva hiyo, ongeza hili kwenye `~/.ssh/config` kwenye kompyuta yako:

```
Host server
    ForwardX11 yes
    ForwardX11Trusted yes
```

Mambo ya kujua:

- **Usalama.** `-Y` huiamini seva na kikao chako cha X: programu juu yake, au mtu yeyote mwenye root huko, anaweza
  kusoma vibonyezo vyako, skrini yako na ubao wako wa kunakili ukiwa umeunganishwa. Itumie na seva unazoziamini tu.
  `-X` ya kawaida humzuia seva, lakini kizuizi hicho kinaweza pia kuzuia `xclip` isisome ubao wako wa kunakili, kwa
  hiyo kubandika kunaweza kutofanya kazi.
- **Kubandika kuna kuchelewa kidogo.** Kila kubandika kwa Navigator huanzisha `xclip` kwenye seva, inayochukua ubao
  wako wa kunakili kupitia mtandao. Mamia machache ya milisekunde ni kawaida kwenye intaneti. Kitufe cha terminal
  yako cha kubandika huepuka safari hiyo. Ikiwa kuchukua kunachukua zaidi ya sekunde 2, Navigator hukata tamaa na
  kubandika nakala yake ya mwisho.
- **Nakala inaweza kutoweka unapokatisha muunganisho.** `xclip` huendelea kutoa maandishi yaliyonakiliwa kutoka kwenye
  seva, kwa hiyo yabandike mahali fulani kwenye kompyuta yako kabla ya kutoka ikiwa unayahitaji baadaye.

### Katika tmux au screen

Ndani ya **tmux**, ruhusu tmux ipitishe maombi ya kunakili ya OSC 52 kwa terminal yako kwa kuongeza hili kwenye
`~/.tmux.conf`:

```
set -g set-clipboard on
```

Usambazaji wa X11 hufanya kazi katika tmux mradi kikao cha tmux kilianzishwa kutoka kikao cha ssh chenye usambazaji.
Kikao kilichoundwa mapema, au kilichounganishwa tena kutoka muunganisho mpya, hubaki na `DISPLAY` ya zamani. Endesha
`export DISPLAY=...` na thamani mpya huko, au anzisha Navigator kwenye dirisha jipya la tmux.

Ikiwa terminal huchapisha takataka unaponakili, unaweza kuzima njia ya terminal kwa kuanzisha Navigator kwa
`NAVKIT_CLIPBOARD=off nav`.

## Utatuzi wa matatizo

**Kunakili hakufanyi chochote, au maandishi hayafiki kwenye programu nyingine.**
Hakuna zana ya ubao wa kunakili iliyosakinishwa, na terminal yako hupuuza ombi la Navigator. Sakinisha `xclip` au
`wl-clipboard` (tazama [Kuanza haraka](#kuanza-haraka)).

**Kubandika hubandika maandishi ya zamani, si niliyonakili sasa hivi katika programu nyingine.**
Navigator haikuweza kusoma ubao wa kunakili wa eneo-kazi na ilitumia nakala yake ya mwisho. Sakinisha zana ya ubao wa
kunakili. Katika Ghostty unaweza pia kuweka `clipboard-read = allow`. Hadi hapo, tumia kitufe cha terminal yako cha
kubandika (Ctrl+Shift+V).

**Shift+Ins hubandika kitu tofauti na Ctrl+V.**
Terminal yako ilinasa Shift+Ins na kubandika *uteuzi msingi* (maandishi ya mwisho uliyoyaangazia popote) badala ya
ubao wa kunakili. Katika Ghostty, iondoe kama ilivyoonyeshwa hapo juu. Katika xfce4-terminal na GNOME Terminal,
tumia Ctrl+V.

**Kitufe hakifanyi chochote kabisa.**
Terminal au eneo-kazi lako huenda linaweka kitufe hicho. Kutoka kwenye nakala ya chanzo ya Navigator unaweza kuona
kinachofika kwa kweli:

```sh
./venv/bin/python tools/keyprobe.py
```

Bonyeza kitufe. Ikiwa hakuna kinachochapishwa, terminal ililiweka. Bonyeza `q` mara mbili ili kutoka. Tumia kitufe
kingine kati ya zilizoorodheshwa hapo juu, au funga chako mwenyewe (sehemu inayofuata).

**Kupitia ssh, maandishi yaliyonakiliwa hayafiki kwenye kompyuta yangu.**
Seva haina eneo-kazi, na terminal yako ya ndani hupuuza OSC 52. Tumia usambazaji wa X11 (`ssh -Y`), au terminal
inayounga mkono OSC 52; tazama [Kwenye seva ya mbali kupitia ssh](#kwenye-seva-ya-mbali-kupitia-ssh).

**Kupitia ssh, kubandika huchukua muda.**
Kwa usambazaji wa X11, kila kubandika huchukua ubao wako wa kunakili kupitia mtandao. Tumia kitufe cha terminal yako
cha kubandika (Ctrl+Shift+V) kwa maandishi kutoka kwenye kompyuta yako; hakihitaji safari hiyo.

**Inafanya kazi kwenye terminal moja na si nyingine.**
Hilo ni la kawaida. Angalia terminal hiyo katika [Maelezo ya terminal](#maelezo-ya-terminal).

## Kubadilisha funguo

Kila kitufe ni chako kubadilisha katika **Chaguo > Usanidi > Njia za mkato**, au katika
`~/.config/navigator/keybindings.ini`. Amri inaweza kuwa na funguo kadhaa, zilizotenganishwa kwa koma:

```ini
clipboard_cut = shift+delete, ctrl+x, ctrl+alt+x
clipboard_copy = ctrl+insert, ctrl+c, ctrl+alt+c
clipboard_paste = shift+insert, ctrl+v, ctrl+alt+v
```

Kitufe kinaweza kuwa cha amri moja tu mahali pamoja. Ili kumpa kitu kingine Ctrl+C kwenye kihariri, kiondoe kwanza
kutoka `clipboard_copy`.

Navigator huandika faili pamoja na chaguo-msingi zake zote inapoanza kwa mara ya kwanza, na hubaki na kile
kilichoandikwa humo. Ikiwa faili yako ni ya zamani kuliko badiliko la chaguo-msingi, hubaki na funguo zako za zamani.
Chagua amri katika kisanduku cha mazungumzo cha Njia za mkato na ubonyeze **Chaguo-msingi** ili kuchukua mpya.
