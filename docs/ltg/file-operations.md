# Darbeibys ar failim

Kopiešona, puorvītuošona, saišu izveiduošona, sadaleišona i kodiešona dorbojās ar atlasi: aktivuo paneļa atzeimātajim
failim voi ar failu zam kursora, ka nikas nav atzeimāts. Leluokuo daļa nu jim attaisās ar ūtra paneļa direktoreju kai
vītu, kur īlikt rezultatu.

## Kopiešona i puorvītuošona

`F5` kopej atlasi, a `F6` puorsauc voi puorvīta jū. Obydivi attaisa vīnu pošu lūgu: rindu, kur nūruodeit mierķi,
kopiešonys režimus i četrys īstatejumus.

![Kopiešonys lūgs: kur kopēt, kū dareit ar failim, kas jau ir, i četrys īstatejumi](shots/copy.svg)

### Kur kopēt

Tys, kū īrakstit rindā, nūsoka, kas nūtiks:

| Kū īrakstit | Kū tys nūzeimoj |
|---|---|
| Direktoreja, kas jau ir, voi vuords, kas beidzās ar `/` | Faili īt tymā direktorejā |
| Vuords ar `*` voi `?` | Kotrs fails teik puorsaukts piec maskys tī, kur tys nūkiļ |
| Cyts vuords, ka ir atlaseits vīns fails | Faila jauns vuords |
| Cyts vuords, ka ir atlaseiti vairuoki faili | Direktoreja, kas tiks izveidota i kurā faili tiks nūkopāti |

Maska teik attiecynuota iz vuordu i paplašynuojumu atsevišķi: `*.bak` dūd kotram failam paplašynuojumu `bak`. Maska
bez punkta aptver vysu vuordu, tok `*` atstoj kotru vuordu tai, kai tys ir.

`F10` voi poga *Kūks* izavielej direktoreju nu kūka. `Down` rindā attaisa viesturi ar vītom, kur jau kopējit.

### Kū dareit ar failim, kas jau ir

| Režims | Kū tys dora |
|---|---|
| *Puorraksteit vysus asūšūs failus* | Aizvīta jūs bez vaicuošonys |
| *Pīvīnuot vysim asūšajim* | Pīvīnoj kotru failu pi jau asūša faila golu |
| *Vaicuot par puorraksteišonu* | Vaicoj par kotru. Atbyldi var attiecynuot iz vysim palikušajim |
| *Izlaist vysus asūšūs failus* | Atstoj jūs mīrā i kopej cytus |
| *Atjaunuot vacūs failus* | Aizvīta failu tik tod, ka kopejamais ir jaunuoks |

Kod vaicoj, *Puorsaukt* leidz dūt kopejai cytu vuordu.

### Īstatejumi

- *Puorbaudeit breivū vītu* aptur kopiešonu, ka mierķī nav pīteikami vītys.
- *Saglobuot atributus* atstoj kopejom atļuovys, eipašnīku i laikus. Kū nabyva īspējams saglobuot, tys teik
  paziņuots; pati kopiešona tai pat izadora.
- *Sekuot saitem* kopej tū, iz kū saite nūruoda, a na pošu saiti.
- *Dzēst olūta failus* dzēš originalus piec kopiešonys, tai kopiešona kļist par puorvītuošonu.

Režims i īstatejumi teik atguodāti, kamār naizīti nu Navigator.

### Kamār dorbs nūtiek

Progresa lūgs ruoda ātrumu i atlykušū laiku. *Fons* aiznes kopiešonu fonā, lai varātu dorbuotīs tuoļuok: izvieļnis
joslā ruodās procents, i klikšķs iz tuo atgrīž lūgu. Ka kopiešonai fonā rūnās vaicuojums, procents ruoda `?` i gaida
jius. *Aptureit* vaicoj, voi tīšom pamest kopiešonu.

Nūkopātī faili zaudej atzeimi; izlaistī faili jū patur.

`Ctrl+Z` atsauc kopiešonu; sk. [Atsaukšona](#atsaukšona).

## Direktorejis izveiduošona

`F7` izveidoj direktoreju aktivajā panelī. Īrakstit ceļu, pīmāram `a/b/c`, lai izveiduotu vysys direktorejis pa ceļam,
voi vairuokus vuordus, atdaleitus ar `;`, lai izveiduotu vairuokys.

![Direktorejis izveiduošonys lūgs ar rindu vuordam](shots/make-directory.svg)

## Uotruo puorsaukšona

`Shift+F6` voi *Fails > Puorsaukšonys reiki > Uotruo puorsaukšona* mozā lūgā vaicoj faila zam kursora jaunū vuordu.
Tys puorsauc vīnu failu tai pat vītā; lai puorvītuotu failu voi puorsauktu vairuokus piec maskys, lītojit `F6`.

## Grupys puorsaukšona

`Alt+A` voi *Fails > Puorsaukšonys reiki > Grupys puorsaukšona* puorsauc atzeimātūs failus piec vīna šablona. Saroksts
apakšejā pusē ruoda kotru jaunū vuordu, pyrms kas ir izdareits, a rinda zam juo pasoka, kas nav kuorteibā, ka vuordu
navar lītuot: tukšs vuords, vuords ar `/`, diveju failu vīns vuords voi vuords, kas jau ir aizjimts.

![Grupys puorsaukšonys lūgs: maskys, meklēšona i aizstuošona, īstatejumi, numeraceja i vacū i jaunū vuordu saroksts](shots/multi-rename.svg)

Jauns vuords rūnās treis sūļūs.

**Maskys.** *Vuorda maska* veidoj vuordu, a *Paplašynuojuma maska* paplašynuojumu. Teksts teik jimts tai, kai ir, a
vītturis kvadratiskajūs īkovūs teik aizvītuots:

| Vītturis | Kū tys nūzeimoj |
|---|---|
| `[N]` | Vacais vuords bez paplašynuojuma |
| `[N3]` | Juo trešais rokstzeime |
| `[N2-5]` | Juo rokstzeimis nu ūtrys da pīktuos |
| `[N2-]` | Nu ūtruos rokstzeimis da golam |
| `[N2,4]` | Četrys rokstzeimis nu ūtruos |
| `[N-3-]` | Pādejuos treis rokstzeimis |
| `[E]` | Vacais paplašynuojums, grīzts tai pat |
| `[P]` | Direktorejis, kurā ir fails, vuords, grīzts tai pat |
| `[C]` | Numeraceja nu *Numeraceja*, *Sūļs* i *Cipari* |
| `[C10+5:3]` | Numeraceja, kas suok ar 10, kuopj pa 5 i ir treis ciparu garuma: 010, 015, 020 |
| `[Y]` `[M]` `[D]` `[h]` `[m]` `[s]` | Faila modificiešonys datums i laiks |
| `[[]` `[]]` | `[` i `]` |

Tukša paplašynuojuma maska atstoj vuordu bez punkta.

**Meklēšona i aizstuošona.** *Meklēt* i *Aizstuot ar* dorbojās ar vysu vuordu, kuru izveidoja maskys.

- *Regularuo izteiksme* lītoj meklējamū kai regularū izteiksmi; aizstuošonā tod var lītuot `\1` grupai.
- *Reģistrjuteigs* škir lelūs i mozūs burtus.
- *Viņ pyrmuo atbylsteiba* aizstoj vīnu atbylsteibu kotrā vuordā, a na vysys.

**Burtu reģistrs.** *Namaineits*, *mozī burti*, *LELĪ BURTI*, *Vuordi Ar Lelū* voi *Pyrmais burts lels*.

*Sakuortuot nūsaukumus* salaboj vuordus pyrms treju sūļu: baiti, kas nav UTF-8, teik laseiti izavielātajā *Kodu lopa*,
vadeibys rokstzeimis kļist par `_`, a vuordi vīnā direktorejā, kas atsaškir viņ ar lelūs i mozūs burtu reģistru,
teik numeruoti.

Fails, kura vuords izguoj tys pats, teik atstuots mīrā. Vuordi, kas mainuos vītom storp failim, `a` iz `b` i `b` iz `a`,
teik puorsaukti pareizi.

### Nūsaukumi, kurus vajag sakuortuot

*Fails > Puorsaukšonys reiki > Atlaseit bojuotūs nūsaukumus* atzeimoj kotru failu panelī, kura vuordu *Sakuortuot
nūsaukumus* mainātu: vuordu, kas nav dereigs UTF-8, vuordu dekomponātā Unicode formā, vuordu ar vadeibys rokstzeimi
i vuordus, kas nu cyta atsaškir viņ ar lelūs burtu reģistru. Tod `Alt+A` ar īzeimātu *Sakuortuot nūsaukumus* jūs
puorsauc.

## Dzēšona

`F8` voi `Del` ar tukšu komandrindu dzēš atlasi piec vaicuošonys. `Shift+F8`, `Shift+Del` voi *Fails > Dzēst vīnu
failu* dzēš failu zam kursora, vīnolga kas ir atzeimāts.

![Dzēšonys lūgs, kas vaicoj, voi dzēst failu, ar īstatejumu Rekursiva dzēšona](shots/erase.svg)

- *Rekursiva dzēšona* dzēš direktorejis ar vysu, kas tymā ir, navaicojūt par kotru.
- *Puorvītuot iz atkrytni* ir radzams, ka teik lītuota [Atkrytne](drives.md#atkrytne). Ka īzeimis nav, faili teik dzēsti
  iz vysod.

Bez *Rekursiva dzēšona* jius vaicoj par direktoreju, kas nav tukša, i par failim, kuros nav atļuovis raksteit; iz
kotru vaicuojumu var atbiļdēt vysim palikušajim. Kurys vaicuošonys vysod teik dareitys, nūsoka lopā
[Apstyprynuojumi](settings.md#apstyprynuojumi) īstatejumūs.

Garu dzēšonu var aiznest fonā, kai i kopiešonu.

## Atsaukšona

`Ctrl+Z` voi *Fails > Atsaukt darbeibu* atsauc pādejū failu darbeibu, a vēļreiz nūspīžūt, tū pyrms tuos, da
pīcdesmit. Jei pasoka, kū grib dareit, i vaicoj pyrms tuo.

| Darbeiba | Kū Atsaukt dora |
|---|---|
| Kopiešona, `F5` voi īlīkšona | Nūjam, kū kopiešona izveidoja, a viņ tūs failus, kurus piec tuo nikas naizmaineja: diskā iz Atkrytni, cytur iz vysod |
| Puorvītuošona, `F6` voi izgrīšona i īlīkšona | Puorvīta failus atpakaļ |
| Puorsaukšona, `F6`, `Alt+F6`, `Shift+F6` voi `Alt+A` | Atdūd vecūs vuordus |
| Dzēšona iz [Atkrytni](drives.md#atkrytne) | Atjauna failus nu Atkrytnis |
| `F7` jauna direktoreja | Nūjam jū, ka tei vēļ ir tukša |

Fails, kuru kopiešona voi puorvītuošona aizvītuoja, ir zaudāts iz vysod, i vaicuojums pasoka, cik tuo bejs. Dzēšonu
iz vysod, atributus i saitis atsaukt nav īspējams, ni kopiešonu, ni puorvītuošonu iz arhivu voi nu tuo. Darbeibu
saroksts pastuov, kamār Navigator naizīt, i ir kūpejs vysim failu puorvaldnīka lūgim. Kamār komandrindā ir teksts,
`Ctrl+Z` palīk komandrindai.

## Faila atributi

`Alt+E` maina atlasis atributus. Teik attiecynuots viņ tys, kū jius mainejot, tai ka faili, kuri atsaškir cytā, patur
sovys atškireibys. *Rekursivi* attiecynoj izmaiņu ari iz vysu, kas ir direktorejūs.

![Faila atributu lūgs lopā Režims: atļuovu bitys, oktalais režims, lītuotuojs, grupa i datums](shots/file-attributes.svg)

- *Režims* ir atļuovys: režģs ar laseit, raksteit i izpyldeit eipašnīkam, grupai i cytim, tys pats kai oktals skaitlis,
  eipašnīks i grupa, datums i laiks. Režģī `R`, `W` i `X` īzeimoj vysu rindu.
- *ACL* uzskaita pīkļuvis kontrolis īrakstus ūtrpus režima, i pīvīnoj, lobuoj i dzēš jūs.
- *Xattr* uzskaita paplašynuotūs atributus.
- *Karūdzeni* ir failu sistemys karūdzeni, kai nagrozomais i viņ pīvīnuojamais.

Lauks ar `?` nūzeimoj, ka faili tymā atsaškir; atstuojit jū mīrā, lai kotrs fails paliktu, kaids ir.

### ACL īraksti

*Pīvīnuot* i *Lobuot* lopā *ACL* attaisa vīnu īrakstu. *Tips* pasoka, voi tys nūsauc lītuotuoju voi grupu, *Vuords*
izavielej kuru, a *Atļuovys* ir *Laseit*, *Raksteit* i *Izpyld.*. *Nūklusiejuma, kū manto jauni faili* padora jū par
direktorejis nūklusiejuma īrakstu: kas teik izveidots direktorejā, tū manto.

### Paplašynuotī atributi

*Pīvīnuot* i *Lobuot* lopā *Xattr* attaisa vīnu atributu, juo *Vuords* i *Vierteiba*. Vierteiba ir teksts, voi `0x`,
kam sekoj heksadecimali cipari, voi `0s`, kam sekoj base64. Pēdiņys ap vierteibu patur jū par tekstu.

## Saitis

`Shift+F5` izveidoj saitis iz atlasi direktorejā, kuru nūsaucit.

![Saitis izveiduošonys lūgs: kur īt saite, simboliskuo voi cītuo, i īstatejums Relativa saite](shots/links.svg)

- *Simboliskuo saite* izveidoj mozu failu, kurā ir originala ceļs. Jei var nūruodeit iz direktoreju i iz cytu disku.
- *Cītuo saite* dūd failam ūtru vuordu. Jei dorbojās viņ ar failim i viņ tymā pošā failu sistemā.
- *Relativa saite* raksta ceļu relativi pret saiti, tai saiti i originalu var puorvītuot kūpā. Jei attiecynuos viņ iz
  simboliskuos saitis.

*Fails > Saitis* ir vairuok: saitis mierķa lobuošona, saišu padareišona relativom voi absolutom, bojuotū saišu
atzeimešona i vysu vuordu, kurus ir cītuo saite saistoms failam, ruodeišona.

### Saišu mierķa maiņa

*Fails > Saitis > Maineit saitis mierķi* maina atlaseitās simboliskuos saitis.

- Ka ir atlaseita vīna saite, rindā ir juos mierķis, kuru var lobuot. *Relativa saite* raksta jaunū mierķi relativi pret
  saiti.
- Ka ir vairuokys, *Meklēt* i *Aizstuot ar* maina vīnu pošu kotra mierķa daļu, kas vajadzeigs, ka kūks ir puorvītuots.

*Padareit relativu* i *Padareit absolutu* puorraksta kotrys atlaseituos saitis mierķi ūtraiļ, sasnīdzūt tū pošu failu.
*Atlaseit bojuotuos saitis* atzeimoj kotru saiti panelī, kas nikur nanūruoda: tuos, kuras sarokstā ir atzeimātys ar `!`,
ka nav ikonu.

### Vysi faila vuordi

Failam ar cītajom saitem ir vairuoki vuordi, vareit, dažaidūs direktorejūs. *Fails > Saitis > Ruodeit cītuos saitis* atrūn
vysus vuordus, kuri failam zam kursora ir juo failu sistemā, i uzskaita jūs panelī, kai [Find file](panels.md#failu-meklēšona)
uzskaita atrostū; `Enter` iz `..` īt atpakaļ. Direktorejis, kuras jius navarit laseit, teik izlaistys, tai ka vuordu
var atrast mozuok, nakai failam ir. Detalā skota kolona *Saitis* ruoda, cik vuordu fails ir.

## Sadaleišona i apvīnuošona

*Fails > Sadaleit/apvīnuot* dorbojās ar failu zam kursora, a faila vuords nūsoka, kuru nu diveju dorbeibu tys dora.

### Sadaleišona

Kotru parostu failu sadaleja daļuos ar vuordim `NAME.001`, `NAME.002` i tai tuoļuok direktorejā, kuru nūsaucit.

![Faila sadaleišonys lūgs: kur īt daļys, daļys lelums i kontrolsummys faila īstatejums](shots/split.svg)

- *Daļys lelums* ir kotrys daļys lelums: baitu skaits voi skaitlis ar `K`, `M` voi `G`, pīmāram `100M` voi `1.44M`.
- *Raksteit kontrolsummys failu (.crc)* ari īraksta `NAME.crc`, kurā ir faila vuords, lelums i kontrolsumma. Ar jū
  apvīnuotū failu var puorbaudeit.

Fails, kas nav leluoks par vīnu daļu, nateik sadaleits. Total Commander, Double Commander i 7-Zip var apvīnuot itūs
daļys.

### Apvīnuošona

Iz daļys (`NAME.001`) voi iz komplekta `NAME.crc` komanda salik failu atpakaļ direktorejā, kuru nūsaucit. Jei lasa
daļys pa kuortai, kamār kuo trūkst. Ar `.crc` failu jei puorbauda ari rezultatu; ka kontrolsumma nasakreit, fails
teik paturāts i jums teik pasaceits.

## UU kodiešona i atkodiešona

UU kodiešona puorvārš jebkuru failu vīnkuoršā tekstā, kuru var syuteit tī, kur atļauts viņ teksts.

### Kodiešona

`Ctrl+F7` kodej failu zam kursora iz `NAME.uue`. Leluos failus raksta sadaļuos, kotru sovā failā.

![UU kodiešonys lūgs: fails, kuru raksteit, prefiksi, kontrolsummys leimiņs, rindys sadaļā i rindu beigys](shots/uu-encode.svg)

- *Prefiksi* pīvīnoj rindys pyrms datim: faila datumu i laiku, lītuotū rokstzeimu tabulu i statistiku.
- *Kontrolsummys leimiņs* pīvīnoj kontrolsummys, lai atkodejūt varātu atrast bojuojumus: nikuo, vysam failam,
  kotrai sadaļai, kotrai rindai voi 64 bitu kontrolsummu.
- *Sadaļys garums* ir datu rindu skaits vīnā sadaļā.
- *Izvadis formats* izavielej, kai rindys beidzās: kai DOS voi kai UNIX.

### Atkodiešona

`Ctrl+F8` atkodej failu zam kursora direktorejā, kuru nūsaucit. Vīnā failā var byut vairuoki kodāti faili i jūs sadaļys
jebkurā kuortā.

- *Puorbaudeit asūšūs failus* vaicoj pyrms faila, kas jau ir, aizvītuošonys.
- *Ruodeit klaidu ziņuojumus* ruoda kotru datūs atrostū klaidu.
- *Saglobuot bojuotūs failus* raksta failu ari tod, ka juo dati bejuši bojuoti.

## Kontrolsummys

Kontrolsummu sarokstā ir kotra faila jaucējsumma, lai failus vēļuok varātu puorbaudeit, voi tī naizmaineits voi
nabojuots.

![Kontrolsummu aprēķynuošonys lūgs: pīci algoritmi, vīns saroksts voi saroksts kotram failam i saroksta vuords](shots/checksums.svg)

*Fails > Kodiešona > Jaucējsummys > Aprēķinuot* aprēķynoj atzeimātū failu i vysa, kas ir atzeimātā direktorejā,
jaucējsummys.

- *Algoritms* ir *MD5*, *SHA-1*, *SHA-256*, *SHA-512* voi *BLAKE2b*.
- *Vīns saroksts vysim failim* raksta vīnu sarokstu, kura vuords ir rindā *Saroksta fails*. *Kotram failam sovs saroksts*
  raksta sarokstu blokus kotram failam.

*Puorbaudeit* lasa atzeimātūs sarokstus voi sarokstu zam kursora, vēļreiz aprēķynoj jūs nūsauktū failu jaucējsummys i
paziņoj, cik sakreit. Faili, kas nasakreit voi trūkst, teik uzskaiteiti zam *Problemys*.

Saroksti ir tī paši, kurus raksta i puorbauda `md5sum`, `sha256sum` i jūs radi, tai ka jebkura puse var puorbaudeit
ūtrys sarokstus. Saroksta algoritmu nūsoka juo vuords, pīmāram `.sha256sum`, `.sha256` voi `SHA256SUMS`, a cytaiž
jaucējsummu garums.

## Teksta puorveiduošona

*Fails > Kodiešona > Teksta puorveiduošona* puorraksta atzeimātūs teksta failus voi failu zam kursora cytā kodiejumā
voi ar cytom rindu beigom. Kotrs fails teik maineits tai pat vītā.

![Teksta failu puorveiduošonys lūgs: kodiejums, kurā raksteit, kai laseit cytus failus i rindu beigys](shots/convert-text.svg)

- *Kodiejums* ir kodiejums, kurā faili teik īraksteiti.
- *Na-UTF-8 laseit kai* ir kodiejums, kuru pījem failam, kas nav UTF-8 i kuram nav baitu seceibys zeimis. Ka nikas nav
  izavielāts, tuods fails teik atstuots mīrā.
- *Rindu beigys*: *Atstuot kai ir*, *LF (Unix)*, *CRLF (DOS, Windows)* voi *CR (vacais Mac)*.
- *Saglobuot failu laikus* dūd kotram puorraksteitajam failam tū laiku, kuru tys bejs.

Fails, kas izaruoda ūtrejs, fails, kura tekstu izavielātais kodiejums navar īraksteit, i ļuoti lels fails teik atstuoti
mīrā, i jums teik pasaceits, kapēc. Fails, kas izguotu namaineits, nateik raksteits.

## Attaiseišona ar

*Fails > Attaiseit ar* attaisa failu zam kursora vīnā nu dorbavērsmys lītuotnem, kuru izavielej nu saroksta ar tom, kas
dorbojās ar juo tipu, i pyrmū pastuoveigū.

- *Cytys lītuotnis* uzskaita vysys cytys īinstaleitūs lītuotnis.
- *Īstateit nūklusātū* izavielej lītuotni, kurā šū tipu attaisa nu tuo laika, i nikuo naattaisa.
- *Komanda...* vaicoj piec sovys komandrindys. `!.!` tymā nūzeimoj failu; bez tuo faila vuords īt golā. Komanda
  struoduoj konsolē, i kotram paplašynuojumam ir lītuotūs komandu viesture.

Tai vajag dorbavērsmys `gio` voi KDE reikus; sk. *Dorbavērsma: sējumi, saitis, failu attaiseišona* lopā
[Sakari](settings.md#sakari) īstatejumūs. Fails serverī teik pyrma atnests. Kū lītuotne izmaina, tys nateik syuteits
atpakaļ; kū izmaina *Komanda...*, tys teik syuteits, kod komanda beidzās.

`Enter` iz faila, kuru nivīns īraksts `extensions.ini` najam, ari attaisa tū dorbavērsmys lītuotnē, kamār ir īzeimāts
*Cytus failus dorbavērsmā* lopā [Failu paneli](settings.md#failu-paneli).

## Drukuošona

`Ctrl+F9` voi *Fails > Drukuot* drukoj atlaseitūs failus piec vaicuošonys. Tī īt iz sistemys printeri ar `lp`, voi
`lpr`, ka `lp` nav, kuri drukoj iz `$PRINTER` voi nūklusiejuma printeri. Direktorejis teik izlaistys, i kotram failam
atzeime teik nūjimta, kod tys ir aizgojs iz printeri. Redaktors drukoj sovu tekstu ar `F8`.
