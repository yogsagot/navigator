# Īstatejumi

*Īstatejumi > Īstatejumi* satur vysus īstatejumus piecpadsmit lopuos. `Ctrl+PgUp` i `Ctrl+PgDn` puormaina lopys;
īrokstuos *Īstatejumi > Konfiguraceja* i *Īstatejumi > Failu puorvaldnīks* attaisa lūgu juos pošys lopā. Ka pele
paliek iz opcejis, parūdās, kū tei dora.

*OK* pīmāro izmainis uzreiz i īraksta jis `navigator.ini`. *Atceļt* jis atmatej.

![Īstatejumu lūgs Apstyprynuojumu lopā, lopu ciļnis augšā](shots/settings.svg)

## Sistema

![Īstatejumu lūgs Sistemys lopā: opcejis, pagaidu direktoreja, kū dareit nagaidūtā klaidā, aptuori ziņuojums i root pīkļuve](shots/settings-system.svg)

- *Īškejais redaktors* i *Īškejais skotuojs*: `F4` i `F3` lītoj Navigator pošu redaktoru i skotuoju. Izslēgtys,
  tī paleidž programu, kas nūruodeita `$EDITOR` i `$PAGER`.
- *Sistemys storpliktuve*: kopēt iz dorbavērsmys storpliktuvis i īlīkt nu tuos. Izslēgta, Navigator tur sovu
  storpliktuvi.
- *Ruodeit slāptūs failus*: jauns paneļs ruoda slāptūs failus. `Ctrl+H` puorslādz vīnu paneli.
- *Sinhr. piec kopiešonys*: kotrs nūkopātais fails teik īraksteits iz diska, pyrms tys skaitēs gataveibā.
- *Īškejais terminals*: `Ctrl+O` ruoda konsuli Navigator vydā. Izslēgts, tys atdūd vysu terminalu čaulai.
- *Maksimizēt lūgus* i *Komandu lūgi modali*: kai attaisās komanda, kas teik paleista pošys lūgā.
- *Pagaidu direktoreja*: kur īt pagaidu faili. Tukša nūzeimoj `$TMPDIR`.
- *Nagaideitys klaidys*: nagaidūta klaida voi ruoda ziņuojumu ar juos detalim, voi aiztaisa Navigator i izdrukoj
  jis.
- *Ziņuot par aptuori piec*: cik sekunžu Navigator drīkst napīsaceit, pyrms īmesls teik īraksteits `errors.log`.
- *Root pīkļuve*: kai suoļu, kuram atteica atļauju, var dareit vēļreiz kai root: ar `sudo`, ar `pkexec` voi nikod.
- *Turēt root vaļā dīkstuovē*: cik minutu root pīkļuve paliek vaļā piec pādejuo lītuojuma. Sk.
  [Dorbs kai root](as-root.md).

## Suokšona

![Īstatejumu lūgs Suokšonys lopā: suokšonys i beigšonys opcejis](shots/settings-startup.svg)

- *Lītuotuoja izvieļne*: lītuotuoja izvieļnis (`F2`) attaisās, kod Navigator suokās.
- *Nūteireit viesturi*: viesturis īraksti, kas nav piespraustī, teik nūjimti kotrā suokšonā.
- *Izīt piec dīkstuņdis*: Navigator aizīt piec stundys bez tausteņa nūspīdiena voi klikšķa.
- *Automatiski saglobuot dorbavērsmu*: lūgi teik saglobuoti, kod izīt, i atsagrīž nuokamajā suokšonā.
- *Saglobuot direktoreju*: aktivais paneļs paturr sovu direktoreju piec komandys i atjaunuotajā dorbavērsmā.

## Saskarne

![Īstatejumu lūgs Saskarnes lopā: ekrana opcejis, viesturis lelums i padūma aizture, i volūda, kruosys, glifi, atzeimis, virzīņs, ciļnis i lūgu josla](shots/settings-interface.svg)

- *Pulksteņs*, *Slēpt izvieļņu jūslu*, *Slēpt statusa rindu*: pulksteņs izvieļnis jūslā, pati izvieļnis josla leidz
  `F10`, i taustenu josla apakšejā rindā.
- *ESC lītuotuoja ekranam*: `Esc` tukšā komandrindā ruoda konsuli leidz nuokamajam tausteņam.
- *Slēpt komandrindu* i *Autoslēpt komandrindu*: slēpt komandrindu vysod voi tod, kod tei ir tukša.
- *Bloka Insert kursors*: bloka kursors komandrindā.
- *Redaktora poziceja* i *Skotuoja poziceja*: fails atsaveras tymā lūgā i tymā vītā, kurā tys beja palaists.
- *Lobuošonys viesture*, *Skateišonys viesture*, *Direktoreju viesture*: tur sarokstus, kurus ruoda `Alt+PgUp`,
  `Alt+PgDn` i `Alt+Backspace`.
- *Viest. lelums*: cik īrokstu tur kotrs viesturis saroksts.
- *Padūma aizture (ms)*: cik ilgi pele juotur mīrā, kab parūdātu padūmu; 0 nūzeimoj, ka nikod.
- *Volūda*: parakstu i ziņuojumu volūda.
- *Kruosys*: cik kruosu syuteit iz terminalu.
- *Glifi*: kuri zeimi terminala fonta teik pīņemti par esūšim: vīnkuorši ASCII, Unicode voi Nerd Font ikonys.
- *Aptymsuot aiz dialogim*: tys, kas ir aiz dialoga, teik zeimāts bolynuok.
- *Atzeimis*: kai teik zeimāti atzeimes lauki i izlūsis pogys.
- *Teksta virzīņs*: nu kreisys iz lobū, nu lobys iz kreisū voi kai tū lasa volūda.
- *Īst. šķierklis*: kur ituo lūga ciļnis ir radzamys.
- *Lūgi izvieļnē*: voi atvārtī lūgi ir sarokstā izvieļnis jūslā, pa numeram voi ar nūsaukumim.

## Apstyprynuojumi

Kotra atzeimes lauks īstoda, ka Navigator pyrms darbeibys jautoj: vīna faila dzēšona, vairuoku failu dzēšona,
napatukšys direktorejis dzēšona, viņ lasomu failu dzēšona, direktorejis izveide, kuru nūsauc kopiešona,
vylkt-i-nūmest, izīšona, saglobuošona redaktorā, gruomotzeimis dzēšona i komandu lūga aiztaiseišona, kod tuo
komanda vēļ struodoj.

## Saudzātuoji

![Īstatejumu lūgs Saudzātuoju lopā: izalaseitī i pīejamī ekrana saudzātuoji i laiks, pyrms kura suokās vīns](shots/settings-savers.svg)

Ekrana saudzātuojs pīvēļ ekranu piec laika bez tausteņa nūspīdiena voi klikšķa.

- *Izalaseitī* saudzātuoji mainuos pa rindai. *Pīvīnuot* puorceļ vīnu nu *Pīejamī*, a *Nūjimt* jū nūjam.
- *Laiks* ir cik ilgi gaideit, voi *Nikod*.
- *Pele suoc saudzātuoju*: pelis pīvuiršona augšejā lobajā styurī suoc saudzātuoju uzreiz; kamār tei ir apakšejā
  lobajā styurī, nivīns nasuokās.

## Vaļsts

![Īstatejumu lūgs Vaļstis lopā: datuma formats, laiks, nedeļys pyrmā dīna, kalendars i pīmārs](shots/settings-country.svg)

- *Datuma formats*: kuordeiba, kurā roksta datumus, voi *Pīlāguots* ar formatu, kas ir izrakstēts rindā *Sovs
  formats*.
- *Laiks*: 12 stundu voi 24 stundu pulksteņs.
- *Nedeļa suokuos*: kalendaru nedeļys pyrmuo dīna.
- *Kalendara sistema* i *Kalendara skots*: kuru kalendaru ruoda lūgs *Kalendars* i voi tys stov pi Gregora
  kalendara.

*Pīmārs* ruoda datumu i laiku, rakstātus izavielātajā veidā.

## Redaktors/Skotuojs

![Īstatejumu lūgs Redaktora/Skotuoja lopā: redaktora opcejis, skotuoja opcejis, molys, tab lelums, rindu beigys i rezervis kodiejums](shots/settings-editor-viewer.svg)

Ar kū suoc jauns redaktora voi skotuoja lūgs. Lelāku daļu nu redaktora opceju var puorslēgt vīnam lūgam nu juo
izvieļnis *Īstatejumi*.

Redaktora opcejis:

- *Rezervis kopejis*: saglobuojūt ar `F2`, vacais fails paliek kai `NAME.bak`.
- *Backspace nūjem atkuopi*: `Backspace` suokuma tukšumūs īt atpakaļ iz augšejuos rindys atkuopi.
- *Autoīkovys*: īrakstūt `(`, `{` voi `[`, teik īraksteits ari juo pors.
- *Autoatkuope*: `Enter` atkuopj jaunū rindu tai pat, kai augšejū.
- *Autopuornese* i *Leidzynuot puornesūt*: rinda, kas rakstāta aiz lobuos molys, teik puornasta, i palykušuo rinda
  teik paplašynuota leidz molai.
- *Vertikali bloki*: bloki teik atzeimāti kai kolonys.
- *Optimala aizpylde*: tukšumi, kas aizsnādz tab pasteidzi, teik raksteiti kai tabulaceja.
- *Izceļt rindu* i *Izceļt kolonu*: kursora rinda i kolona teik izceltys.
- *Pastuoveigi bloki*: bloks paliek atzeimāts, kod kursors kustās. *Puorraksteit blokus*, kod tys ir izslēgts:
  rakstūt i īlīkūt bloks teik aizvītuots.
- *Blokēt failu*: redaktors tur sovam failam bloku, kuru redz cyti programi.
- *Tab tausteņs īrok tabulaceju*: `Tab` īrok tabulaceju, na tukšumus.
- *Rindu numeri*: rindys teik numaruotys kreisajā molā.
- *Opceju jūsla*: apakšejais rūbs ruoda lūga opcejis, i klikšķis puorslādz vīnu.

Skotuoja opcejis: *Hex režims* attaisa failus hex, *Puornest rindys* puornas garys rindys, a *Opceju jūsla* ir
tai pat, kai redaktoram.

- *Kreisuo mola*, *Lobuo mola*, *Rindkūpa*: molys [rindkūpys formatešonai](editor.md#molys).
- *Tab lelums*: tabulacejis plotums.
- *Rindu beigys (redaktors)*: rindys beigys, kuras teik dūtys jaunam failam.
- *Rezervis kodiejums*: kai redaktors lasa failu, ka tys nav UTF-8.

## Skotuoja tipi

![Īstatejumu lūgs Skotuoja tipu lopā: kotrs faila vaids, kuru F3 ruoda īpaši, ar lauku, kas jū īslādz, i juo failu maskom](shots/settings-viewer-types.svg)

Kurus failus `F3` ruoda cytaiž nakai jūs tekstu: Markdown i HTML kai lopu, ANSI muokslu juos kruosuos, attālus kai attālus, CSV i TSV kai tabulu, i struktureitūs failus (JSON, YAML, TOML, XML) kai kūku. Kotram ir
lauks, kas jū īslādz, i rinda ar [failu maskom](panels.md#failu-maskys), kuras saka, kam tys atteicas. *SQLite
datubazis* ir maska failim, kurus attaiseit kai datubazi.

## Failu paneli

![Īstatejumu lūgs Failu paneļu lopā: paneļu uzvedeiba i ruodeišonys opcejis, lobuo poga i direktoreju īstatejumu atguodoušona](shots/settings-file-manager.svg)

Uzvedeiba:

- *Auto direktorejis maiņa*: paneļs sekoj kursoram kūkā pi juo.
- *Vylkt-i-nūmest nu kolonom*: failus var vylkt nu paneļa ar peli.
- *Skaņa piec kopiešonys*: terminala zvaņs skan, kod kopiešona beidzās.
- *ENTER attaisa arhivu*: `Enter` iz arhiva īt tymā kai direktorejā.
- *ENTER montej diska attālus*: `Enter` iz `.iso` voi `.img` faila jū montej i attaisa.
- *SPACE puorslādz atlasi*, *DEL dzēš failu(s)*, *BS - iz augšejū direktoreju*: itī tausteņi dorbojās iz paneļa,
  kamār komandrinda ir tukša.
- *Lītuot ←/→ tausteņus*: bulys, `Home` i `End` redagej komandrindu, kurā ir teksts. Izslēgts, tī dora tū ar
  `Shift`.
- *Automatiski atjaunuot paneļus*: paneļs vēļreiz lasa sovu direktoreju, kod tei maineitys iz diska.
- *F8 puorvītoj iz atkrytni*: `F8` puorvītoj failus iz Atkrytni, nadzēšūt jūs.
- *Cytus failus dorbavērsmā*: `Enter` iz faila, kuram nav nūsaceitys programys, attaisa jū dorbavērsmys
  programā.
- *Kursoru īprīkšejā vītā*: atgrīžūtīs direktorejā, kursors ir tur, kur tys beja palaists.
- *Millera kolonu plotums*: kolonys plotums Millera skotā.

Ruodeišona:

- *Viersroksti*: virsrakstu rinda zam kolonom.
- *Info daleituojs*: linija vyrs kūpsummom zam saroksta.
- *Atlasis zeime* i *Atl. zeime*: atlasāts fails teik atzeimāts ar zeimi, i kuru zeimi.
- *Saitis mierķs*: rinda zam paneļa ruoda, kur sasaisteita simbolyska saite.
- *Opceju karūgi*: apakšejais rūbs ruoda paneļa opcejis, i klikšķis puorslādz vīnu.

*Lobuo poga* izavielej, kū lobuo pelis poga dora panelī: attaisa konteksta izvieļni voi atzeimoj failus.
*Atguoduot direktoreju īstatejumus* izavielej, kuri direktoreji tur sovu kuortuošonu, skotu, kolonys i failu masku.

## Info panelis

![Īstatejumu lūgs Info paneļa lopā: rindys, kuras ruoda informacejis paneļs, vysys atzeimātys](shots/settings-drive-info.svg)

Kurys rindys ruoda informacejis paneļs (`Ctrl+L`): direktorejis nūsaukums, juos kūpsummys, fails zam kursora,
medeju dati, sējuma lelums, breivuo vīta i etikete, mašinys atmiņa i direktorejis informacejis fails.

## Paneļu nūklusiejumi

![Īstatejumu lūgs Paneļu nūklusiejumu lopā: kuortuošonys kuordeiba, rindys zam saroksta, kreisais paneļs i paneļa vaids](shots/settings-panel-defaults.svg)

Kai suokās jauna failu puorvaldnīka paneli.

- *Kuortuot piec...* i *Apgrīzta seceiba*: kuordeiba, kurā faili teik uzroksteiti.
- *Direktorejis garums*: kotras direktorejis lelums teik saskaiteits i ruodeits.
- *Aktivais fails*, *Atlaseitī faili*, *Kūpsumma*, *Breivuo vīta*: rindys zam saroksta.
- *Failu izceļšona*: faili teik kruosuoti piec sovys vaida.
- *Izpyldamī pyrmūs* i *Arhivi pyrmūs*: itī faili teik uzroksteiti pyrms cytūs.
- *Jaunuo puorvaldnīka kreisais panelis*: failu paneļs, info paneļs, kūks voi nikas.
- *Paneļa vaids*: vīnkuoršs, detalizāts voi saroksta skots.

## Kolonys

![Īstatejumu lūgs Kolonu lopā: kolonys diskam, failu meklēšonai i arhivam](shots/settings-column-defaults.svg)

Kuras kolonys paneļs ruoda sovā detalizātajā skotā, atseviški treju sarokstu vaidim. `Alt+K` jis maina vīnam
panelim; sk. [Kolonu īstatejumi](panels.md#kolonu-īstateišona).

- *Disks*: direktoreja iz diska voi serverī. Kolonys ir *Lelums*, *Atributi*, *Saitis* (cik vuordu ir failam),
  *Eipašnīks* i *Datums*.
- *Meklēšona*: saroksts, ar kuru [Failu meklēšona](panels.md#failu-meklēšona) pyld paneli. Tys pats kolonu kuorts.
- *Arhivi*: arhivā. *Orig. lelums*, *Sasp. lelums*, *Attīceiba* (cik stipri sapakuots), *Atributi*,
  *Eipašnīks* i *Datums*.

## Izceļšona

![Īstatejumu lūgs Izceļšonys lopā: piecu grupu failu maskys, kuras paneli kruosoj](shots/settings-highlight-groups.svg)

Piecu grupu, kuras paneli kruosoj, [failu maskys](panels.md#failu-maskys): *Attāli*, *Audio i video*, *Dokumenti*,
*Pyrmkods* i *Pagaidu faili*. Fails, kas atbylst grupys maskai, teik ruodeits sovys grupys kruosā, kamār paneļam
ir atzeimāts *Failu izceļšona*. Pošys kruosys pīdar temai, jis maina *Īstatejumi > Kruosys*
([Kruosys](customizing.md#kruosys)).

Itys grupys kruosoj nūsaukumus panelī; kuras kruosys dabuj teksts faila vydā skotuojā i redaktorā, nūsaka
`highlight.ini` ([Sintakses izceļšona](editor.md#sintaksis-izceļšona)).

## Sakari

![Īstatejumu lūgs Sakaru lopā: savīnuojumu laiki, atnastī faili, dorbavērsmys integraceja, ssh parametri i paziņuojumi](shots/settings-remote.svg)

- *Uzturēt savīnuojumu ik piec*: cik bīži teik syuteits ziņuojums, kab savīnuojums ar serveri paliktu vaļā.
- *Gaideit savīnuojumu*: cik ilgi gaideit, kamār serveris atbiļd.
- *Aiztaiseit dīkstuovē piec*: cik ilgi napīlītuots savīnuojums paliek vaļā.
- *Meklēt izmainis ik piec*: cik bīži teik puorbaudeita servera direktoreja, voi tei nav izmainejusēs.
- *Programys maineits fails teik syuteits atpakaļ*: voi tys fails teik atkol augšupīluodēts: piec jautuojuma,
  vysod voi nikod.
- *Dorbavērsma: sējumi, saitis, failu attaiseišona*: kuros dorbavērsmys pakolpuojumus lītuot sējumim, saitem i
  failu attaiseišonai.
- *Attuoluos čaulys ssh parametri*: vuordi, kuri teik pīvīnuoti `ssh` komandai kotrā attuoluo čaulā.
- *Paziņuot, ka ilga darbeiba beidzās napamaneita*: kai dorbavērsmai teik paziņuots, ka ilga darbeiba ir
  beigusēs, kamār terminals beja fonā.
