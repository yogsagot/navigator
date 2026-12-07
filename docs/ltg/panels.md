# Paneli

Failu pōrvaldnīks ruoda divus panelus vīnu pa kreisi, ūtru pa lobi, i kotrā ir vīnys direktorejis faili. Vīns nu paneļu ir aktivais: tamā ir kursora josla, komandys dorbojās ar jō failim i parostai kai vītu rezultatam piedovoj ūtra paneļa direktoreju.

![Paneļs: pyrma direktorejis, tod faili ar jūs lelumim i trejis rindys par failu zam kursora](shots/panel.svg)

## Pārvītuošonuos

| Tausteņs | Kū dora |
|---|---|
| `Tab` | Puorsleigt iz ūtru paneli |
| `Up`, `Down`, `PgUp`, `PgDn`, `Home`, `End` | Pārvītuot kursoru |
| `Enter` | Īt direktorejā voi arhivā, paleist programu voi attaiseit failu |
| `Backspace`, `Ctrl+PgUp` | Īt vacuokajā direktorejā |
| `Ctrl+\` | Īt saknis direktorejā |
| `Ctrl+R` | Puorlaseit direktoreju |
| `Alt+Backspace` | Ruodeit direktorejis, kurys ir bejušys |
| `Alt+=` | Ruodeit tū pošu direktoreju ūtrajā panelī |
| `Ctrl+U` | Apmaini vītom divus panelus |

Burtu rakstēšona īt komandrindā zam paneļim; skotit [komandrindu](console.md).

Paneļs pats puorlosa sovu direktoreju, kod tymā kas izmainoj.

## Skati

`Ctrl+Y` puorsleidz paneli cauri trejim skatim:

![Paneļs detalizātajā skotā: kotra faila vuords, lelums, atributi i datums kolonuos](shots/panel-detailed.svg)

- *Vīnkuoršs*: vuordi i lelumi.
- *Detalizāts*: vuordi ar lelumu, atributim, eipašnīku i datumu kolonuos. `Alt+K` izavielej kolonys.
- *Saroksts*: viņ vuordi, vairuokuos kolonuos.

Vīnkuoršajā i detalizātajā skotā `Left` i `Right` ritynoj garus vuordus. Detalizātajā skotā klikšķs iz kolonys golvys kuortoj pēc tuos kolonys, bet ūtrs klikšķs apgrīž kuortu.

`Ctrl+H` ruoda voi slēpj slāptūs failus, bet `Alt+I` ruoda voi slēpj rindys zam saroksta.

## Kuortuošona

`Alt+B` izavielej paneļa kuortu: pēc vuorda, paplašynuojuma, leluma, laika, atributu, eipašnīka voi vaida, kotru jī abejuos viersmuos, voi bez kuortuošonys. Direktorejis vysod ir pyrma failu.

## Failu atzeimuošona

Komandys dorbojās ar atzeimātim failim, voi ar failu zam kursora, ja nivīns nav atzeimāts.

| Tausteņs | Kū dora |
|---|---|
| `Ins`, voi `Space` ar tukšu komandrindu | Atzeimuot voi nūjimt faila atzeimi i īt vāļuok uz leju |
| `Gray +` | Atzeimuot failus, kas atbylst maskai |
| `Gray -` | Nūjimt atzeimi failim, kas atbylst maskai |
| `Gray *` | Apgrīzt atzeimes |
| `Ctrl+A` | Atzeimuot vysu |

Ar pelli vydejuo poga atzeimoj failu, i vylkšona ar jū atzeimoj kotru failu, kuru puorīt. `Shift` voi `Ctrl` ar kreisū klikšķi atzeimoj nu kursora leidz failam, iz kurū nūklikšķynuots.

Rindys zam saroksta saka, cik faili ir atzeimōti i kaids ir jūs kūpejais lelums.

## Uotruo meklēšona

`Ctrl+S` suoc meklēšonu pēc vuorda: ītaipoj pyrmūs burtus i kursors puorīt iz pyrmū vuordu, kas ar tim suocās. Vāļ vīns `Ctrl+S` īt iz nuokamū. `Esc` beidz meklēšonu; kotrs cyts tausteņs jū beidz i dora to, kū parostai dora, tai ka `Enter` īt taišni atrastajā direktorejā.

## Kopiešona cauri storpliktuvei

`Ctrl+C` kopej atlasi, `Ctrl+X` jū izgrīž; `Ctrl+V` cytā direktorejā īlīk tur failus, i jautoj kai [Kopiešona i puorvītuošona](file-operations.md#kopiešona-i-puorvītuošona). `Esc` aizmierst failus. Itī tausteni dorbojās iz paneļa, kamāļ komandrinda ir tukša.

## Ūtra puse

Puse, kas nav aktiva, vītā paneļa var ruodeit kū cytu:

| Tausteņs | Kū ruoda |
|---|---|
| `Ctrl+T` | Direktoreju kūku |
| `Ctrl+Q` | Faila zam kursora uotru skotu |
| `Ctrl+L` | [Informaceju](#informacejis-paneļs) par direktoreju, disku i failu zam kursora |

Tys pats tausteņs atdūd paneli atpakaļ. `Ctrl+F1` i `Ctrl+F2` slēpj kreiso i lobū pusi, `Ctrl+P` slēpj pusi, kas nav aktiva, bet `Alt+Left` i `Alt+Right` pārvītoj atdaleituoju storp pusem.

`Alt+F12` puorslāgs iz Miller kolonom: rindu šaurys kolonys, kotrai direktorejai iz ceļa vīna, ar tuo, kas ir zam kursora, prīkšskotu.

![Miller kolonys: direktoreja src, tymā direktoreja navkit ar widget.py zam kursora, i widget.py teksta suokums](shots/miller.svg)

## Informacejis paneļs

`Ctrl+L` īlīk aktivuo paneļa informaceju ūtra paneļa vītā, i `Ctrl+L` vāļ atdūd paneli. Tys sekoj aktivajam panelim, kod pa jū pārvītuojīs:

![Informacejis paneļs: direktoreja i jūs kūpsumma, fails zam kursora ar tyupu, lelumu, laikim, atributim, eipašnīku i saitem, diska lelums, breivuo vīta i etikete, i atmiņa](shots/info-panel.svg)

- direktorejis vuords, cik failu tymā ir i kaids ir jūs lelums;
- fails zam kursora: jō tyups, lelums, laiki, atributi, eipašnīks, saišu skaits i inode. Attālam, skaņai, video, PDF i programai ir vāļ vairuok: lelums pikseļuos, garums, straumis, lopys voi bibliotekys, kuru programai vajag. Skaņai i video vajadzeigs FFmpeg `ffprobe`;
- failu sistema, kurā ir direktoreja: jōs lelums, breivuo vīta i jōs īreice voi etikete. Serverim — pats servers i kai ir savīnuojums; arhivam — arhivs;
- datora atmiņa, kū programys vāļ var lītuot, i kū pats Navigator aizjam;
- direktorejis informacejis fails, `DirInfo` voi `File_ID.DIZ`, ja tys ir.

Kod ir vairuok, kai īvītojās, `Tab` īvad tastaturu tymā, kab jū ritynuotu ar bulatom, `PgUp` i `PgDn`; pelis ritenis ari ritynoj. [Info panelis](settings.md#info-panelis) lopa īstatejumūs izavielej, kuras rindys ruodeit.

## Vairuoki failu pōrvaldnīki

`Ctrl+F3` attaisa vāļ vīnu failu pōrvaldnīka lūgu. Par pārsleigšonuos storp lūgim skotit [Lūgi](windows.md).

## Failu maskys

Vairuoki lūgi prosa failu masku. Maska ir vīns voi vairuoki šobluoni, atdaleiti ar `;`, kur `*` nūzeimoj jebkaidu tekstu, bet `?` jebkaidu vīnu rokstzeimi. Šoblons, kas suocās ar `-`, izjam tū, kam atbylst, i pādejais šoblons, kam vuords atbylst, izlemj: `*;-*.bak` ir vysi faili, izjamūt rezerves kopejis.

## Paneļa īstatejumi

`Alt+S`, voi *Paneļs > Paneļa īstateišona*, īstota, kai aktivais paneļs ruoda sovus failus. Tuos pošys izvieles vysim jaunim paneļim ir [īstatejumu](settings.md#paneļu-nūklusiejumi) lopā *Paneļu nūklusiejumi*.

- *Kuortuošona* izavielej kuortu: pēc vuorda, paplašynuojuma, leluma, laika, atributu, eipašnīka voi vaida, voi bez kuortys. Izvele *Apgrīzt kuortu* (Reverse order) apgrīž jū.
- *Direktorejis garums* saskaita kotras direktorejis lelumu i ruoda jū.
- *Pošreizejais fails*, *Atlaseitī faili*, *Kopsumma* i *Breivuo vīta* izavielej rindys, kuras ruoda zam saroksta.
- *Failu izceļšona* kruosoj failus pēc jūs tyupa.
- *Izpyldamī pyrmūs* i *Arhivi pyrmūs* saroksta tūs failus pyrma cytu.
- *Faila maska* īrūbežoj paneli iz failim, kas atbylst [maskai](#failu-maskys).

## Filtrs

`Alt+Del`, voi *Paneļs > Atlase > Paplašynuots filtrs*, izavielej, kurus failus paneļs ruoda, pēc jūs paplašynuojumim. Lūgā ir `*` i vīna maska kotram paplašynuojumam, kas atrosts direktorejā.

![Lūgs Filtrs: vīna maska kotram paplašynuojumam direktorejā, divys nu tom atzeimōtys](shots/filter.svg)

- `Space` voi `Ins` atzeimoj masku i īt iz nuokamū. `+` atzeimoj vysys, `-` nivīnu, bet `*` apgrīž atzeimes.
- *Ruodeit* dora, ka paneļs ruoda atzeimōtūs maskys, voi tū, kas ir zam kursora, ja nivīna nav atzeimāta.
- *Slēpt* dora, ka paneļs jūs izlaiž.
- *Slēgt* aizver lūgu. Pēc *Ruodeit* i *Slēpt* tys paliek atvārts, tai ka var turpynuot izvielēties.

Izavielējūt `*`, atkol ruoda vysu.

## Failu meklēšona

`Alt+F7`, voi *Fails > Meklēt*, meklej failus pēc vuorda i pēc tuo, kas tymā ir.

![Lūgs Meklēt failu: faila maska, meklējamais teksts, izvielis i meklēšonys apjūms](shots/find-file.svg)

- *Faila maska* ir tys, kuri vuordi jōmeklej. Vīnkuorš vuords bez `*` i bez punkta atrūn kotru vuordu, kas ar jū suocās.
- *Meklēt* īrūbežoj meklēšonu iz failim, kuros ir tys teksts. Atstuot tukšu, kab meklātu viņ pēc vuorda.

### Izvielis

- *Paplašynuoti* ari pīlīk ierūbežuojumus, kuri īstatiti ar pogu *Nūsacejumi*.
- *Reģistrjuteigs* škir lelūs burtus nu mozūs tekstā.
- *Apakšdirektorejuos* meklej ari apakšdirektorejuos.
- *Vasali vuordi* izlaiž tekstu, kas ir gryuzs garuoka vuorda.
- *Regularuo izteiksme* lasa tekstu kai regularū izteiksmi, kuru sakreit cauri rindom.

### Apjūms

- *Vyss disks* meklej vysā diskā, kurā ir paneļs.
- *Pošreizejuo direktoreja* meklej paneļa direktorejā.
- *Vysi diski* meklej kotrā diskā.

### Rezultati

Atrostī faili tiek rūdeiti panelī ar nūsaukumu *Meklēt:* i maska. Tī var skotēt, redaktēt, kopēt i dzēst kai kotrus cytus failus; rinda zam paneļa saka, kurā direktorejā kotrs fails ir. `Enter` iz `..` atdūd atpakaļ direktorejā, nu kurys meklēja.

### Paplašynuota meklēšona

Poga *Nūsacejumi* īstota ierūbežuojumus, kuri dorbojās, kamāļ *Paplašynuoti* ir atzeimāts:

- *Datums piec* i *Datums pyrma* ierūbežoj failus pēc tuo, kod tī izmainiti. Datumi ir rakstomi gads-mienesis-dīna, piemāram `2026-01-31`.
- *Lelums vaira kai* i *Lelums mozuok kai* ierūbežoj jūs pēc leluma.
- *Vaids* ierūbežoj iz izpyldamajim, simbolyskom saitem, slāptim failim, tikai lasomim failim voi puoržeistom saitem.

*Teireit vysu* nūjam vysus ierūbežuojumus.

### Aizstuošona failuos

`Alt+Shift+F7` attaisa tū pošu lūgu ar vāļ vīnu rindu, *Aizstuot ar*. Tys atrūn failus tai pat i aizstuoj tekstu kotrā nu jūs.

## Saroksta faila izveidošona

`Alt+L`, voi *Paneļs > Izveiduot saroksta failu*, raksta atzeimōtū failu vuordus teksta failā.

![Lūgs Izveiduot saroksta failu: saroksta vuords, darbeiba kotram failam i divys izvielis](shots/make-list.svg)

- *Failvuords* ir fails, kū raksteit. Ja tys jau ir, jiusu jautoj, voi to aizstuot voi pīvīnuot beigom.
- *Darbeiba*, ja ir īroksteita, dora nu saroksta skriptu: vīna rinda kotram failam, ar faila vuordu īlīktu tekstā, kuru jius nūruodit. Vairuokys rindys kotram failam atdaleitys ar `;`.
- *Saglobuot ceļus saroksta failā* raksta kotra faila pylnū ceļu, na viņ vuordu.
- *Automatiski nūteikt ceļu vajadzeibu* raksta ceļu viņ failam, kas nav paša saroksta faila direktorejā.

Darbeibā itī zeimis nūzeimoj kotra faila vuorda daļys:

| Jius raksteit | Tys kļun |
|---|---|
| `!` | Vuords bez paplašynuojuma |
| `.!` | Paplašynuojums ar punktu |
| `!\` | Faila direktoreja, beidzūt ar `/` |
| `!/` | Faila direktoreja bez golēja `/` |
| `!!` | Zeime `!` |

Darbeibai, kurā nivīnys nu itūs nav, faila vuords tiek pīvīnuots beigom: `cp` kļun par `cp vuords`.

## Grupys atlase

`Gray +` atzeimoj paneļa failus, kas atbylst [failu maskai](#failu-maskys), bet `Gray -` nūjam atzeimi. Tī ari ir *Atlaseit grupu* i *Nūjimt grupys atlasi* izvieļnī *Paneļs*.

![Lūgs Atlaseit: failu maska i izvele Izjamūt masku](shots/select-group.svg)

*Izjamūt masku* apgrīž masku: atzeimoj voi nūjam atzeimi failim, kas tai naatbylst.

## Kolonu īstateišona

`Alt+K`, voi *Paneļs > Kolonu īstateišona*, izavielej, kū detalizātais skots ruoda pi kotra vuorda: *Lelums*, *Atributi*, *Saitis*, *Eipašnīks* i *Datums*.

![Lūgs Kolonu īstateišona, ar atzeimōtim Lelums i Datums](shots/columns-setup.svg)

- *OK* ruoda atzeimōtūs kolonys.
- *Īss* ruoda viņ vuordus.
- *Pylns* ruoda vysys kolonys, izjamūt *Saitis*.

Kolonys, ar kurom suocās jauns paneļs, ir īstatejumu lopā [Kolonys](settings.md#kolonys).

## Dublikatu meklēšona

*Paneļs > Meklēt dublikatus* meklej zam paneļa direktorejis failus ar vīnodu saturu i saroksta jūs panelī, kai meklēšona.

![Lūgs Meklēt dublikatus: failu maska attālim, minimalais lelums i atzeimāts Meklēt apakšdirektorejuos](shots/find-duplicates.svg)

- *Faila maska* izavielej, kurys failus saleidzynuot.
- *Minimalais lelums* izlaiž mozuokus failus.
- *Meklēt apakšdirektorejuos* meklej ari zamuokajuos direktorejuos.

Grupys, kuras izškērdoj vysvaira vītys, ir pyrmajuos, i grupys faili turās kūpā, kaidu kuortu paneļs nabyutu. Nikas nav atzeimāts: atzeimoj kopejis, kuru jums nivajag, i dzēs jis ar `F8`. Simbolyskys saitis tiek izlaistys, i divi cītuo saitu vuordi vīnam failam naskaitās par dublikatim.

## Komandys izvade paneli

`Alt+Y`, voi *Paneļs > Komandys izvade paneli*, paleid čaulys komandu paneļa direktorejā i saroksta paneļa sarokstā failus, kurus tei izvad, vīnu faila vuordu rindā. Tys ir komandom, kas atbild uz jautuojumu „kuri faili?”:

![Lūgs Komandys izvade paneli ar ītaipotu git ls-files --modified](shots/panelize.svg)

```sh
git ls-files -m
grep -l TODO *.py
```

Komandrinda, kas suocās ar `|`, dora to pošu bez lūga.

## Direktoreju viesture

`Alt+BkSp`, voi *Paneļs > Direktoreju viesture*, saroksta direktorejis, kur paneli ir bejuši, pādejū pyrmū. *Puorīt* attaisa tū, kas ir zam kursora, aktivajā panelī, bet *Dzēst īrokstu* nūjam jū nu saroksta.

![Lūgs Direktoreju viesture: septiņys direktorejis, pādejū apmeklātū pyrmū, i pogys Puorīt, Dzēst īrokstu i Atceļt](shots/directory-history.svg)

## Direktorejis atguodošona

*Paneļs > Atguoduot itai direktorejai* saglobuoj kuortuošonu, skotu i failu masku, kū paneļs ruoda tagad, i lītoj jūs, kod paneļs ir tymā direktorejā. *Ari juos apakšdirektorejom* ruoda tai kotru zamuoku direktoreju, ja vien kaidai nav atguodots sovs.

*Atguodātūs direktoreju saroksts* ruoda atguodātūs direktorejis. `Enter` īt iz vīnu, `Del` jū aizmierst.
