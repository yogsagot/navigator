# Darbeibys ar failim

Kopiešona, puorvītuošona, saišu izveiduošona, sadaleišona i kodiešona dorbojās ar atlasi: aktivuo paneļa atzeimātajiem
failim voi ar failu zam kursora, ka nikas nav atzeimōts. Lelākuo daļa nu jīm atveras ar ūtra paneļa direktoreju kai
vītu, kur īlikt rezultatu.

## Kopiešona i puorvītuošona

`F5` kopej atlasi, a `F6` puorsauc voi puorvīta jū. Obydivi atver vīnu pošu lūgu: rindu, kur nūruodeit mierķi,
kopiešonys režimus i četrys īstatejumus.

![Kopiešonys lūgs: kur kopēt, kū dareit ar failim, kas jau ir, i četrys īstatejumi](shots/copy.svg)

### Kur kopēt

Tys, kū īrakstit rindā, nūsaka, kas nūtiks:

| Kū īrakstit | Kū tys nūzeime |
|---|---|
| Direktoreja, kas jau ir, voi vuords, kas beidzās ar `/` | Faili īt tymā direktorejā |
| Vuords ar `*` voi `?` | Kotrs fails tiek puorsaukts piec maskys tī, kur tys nūkiļ |
| Cyts vuords, ka ir atlaseits vīns fails | Faila jauns vuords |
| Cyts vuords, ka ir atlaseiti vairuoki faili | Direktoreja, kas tiks izveidota i kurā faili tiks nūkopāti |

Maska tiek attiecynuota iz vuordu i paplašynuojumu atsevišķi: `*.bak` devej kotram failam paplašynuojumu `bak`. Maska
bez punkta aptver vysu vuordu, tok `*` atstoj kotru vuordu tai, kai tys ir.

`F10` voi poga *Kūks* izavielej direktoreju nu kūka. `Down` rindā atver vāsturi ar vītom, kur jau kopējit.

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

- *Puorbaudeit breivū vītu* aptur kopiešonu, ka mierķī nav pītiekami vītys.
- *Saglobuot atributus* atstoj kopejom atļuovys, eipašnīku i laikus. Kū nabyva īspējams saglobuot, tys tiek
  paziņuots; pati kopiešona tai pat izadora.
- *Sekuot saitem* kopej tū, iz kū saite nūruoda, a na pošu saiti.
- *Dzēst olūta failus* dzēš originalus piec kopiešonys, tai kopiešona kļist par puorvītuošonu.

Režims i īstatejumi tiek atceri, kamār naizīti nu Navigator.

### Kamār dorbs nūtiek

Progresa lūgs ruoda ātrumu i atlykušū laiku. *Fons* aiznes kopiešonu fonā, lai varātu dorbuotīs tuoļuok: izvieļnis
joslā parodās procents, i klikšķs iz tuo atgrīž lūgu. Ka kopiešonai fonā rūnas vaicuojums, procents ruoda `?` i gaida
jius. *Aptureit* vaicoj, voi tīšom pamest kopiešonu.

Nūkopātī faili zaudej atzeimi; izlaistī faili jū patur.

`Ctrl+Z` atsauc kopiešonu; sk. [Atsaukšona](#atsaukšona).

## Direktorejis izveiduošona

`F7` izveidoj direktoreju aktivajā panelī. Īrakstit ceļu, pīmāram `a/b/c`, lai izveiduotu vysys direktorejis pa ceļam,
voi vairuokus vuordus, atdaleitus ar `;`, lai izveiduotu vairuokys.

![Direktorejis izveiduošonys lūgs ar rindu vuordam](shots/make-directory.svg)

## Uotruo puorsaukšona

`Shift+F6` voi *Fails > Puorsaukšonys reiki > Uotruo puorsaukšona* mozā lūgā vaicoj faila zam kursora jauno vuordu.
Tys puorsauc vīnu failu tai pat vītā; lai puorvītuotu failu voi puorsauktu vairuokus piec maskys, lītojit `F6`.

## Grupys puorsaukšona

`Alt+A` voi *Fails > Puorsaukšonys reiki > Grupys puorsaukšona* puorsauc atzeimātūs failus piec vīna šablona. Saroksts
apakšejā pusē ruoda kotru jauno vuordu, pyrms kas ir izdareits, a rinda zam jō pasoka, kas nav kuorteibā, ka vuordu
navar lītuot: tukšs vuords, vuords ar `/`, diveju failu vīns vuords voi vuords, kas jau ir aizjimts.

![Grupys puorsaukšonys lūgs: maskys, meklēšona i aizstuošona, īstatejumi, numeraceja i vecū i jaunū vuordu saroksts](shots/multi-rename.svg)

Jauns vuords rodās treis sūļūs.

**Maskys.** *Vuorda maska* veidoj vuordu, a *Paplašynuojuma maska* paplašynuojumu. Teksts tiek jimts tai, kai ir, a
vītturis kvadratiskajūs iekovūs tiek aizvītuots:

| Vītturis | Kū tys nūzeimoj |
|---|---|
| `[N]` | Vecais vuords bez paplašynuojuma |
| `[N3]` | Juo trešais rokstzeime |
| `[N2-5]` | Juo rokstzeimis nu ūtrys da pīktuos |
| `[N2-]` | Nu ūtruos rokstzeimis da golam |
| `[N2,4]` | Četrys rokstzeimis nu ūtruos |
| `[N-3-]` | Pādejuos treis rokstzeimis |
| `[E]` | Vecais paplašynuojums, grīzts tai pat |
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

*Sakuortuot nūsaukumus* salaboj vuordus pyrms treju sūļu: baiti, kas nav UTF-8, tiek lasīti izavielātajā *Kodu lopa*,
vadeibys rokstzeimis kļist par `_`, a vuordi vīnā direktorejā, kas atsaškir viņ ar lelūs i mozūs burtu reģistru,
tiek numeruoti.

Fails, kura vuords izguoj tys pats, tiek atstuots mīrā. Vuordi, kas mainuos vītom starp failim, `a` iz `b` i `b` iz `a`,
tiek puorsaukti pareizi.

### Nūsaukumi, kurus vajag sakuortuot

*Fails > Puorsaukšonys reiki > Atlaseit bojuotūs nūsaukumus* atzeimoj kotru failu panelī, kura vuordu *Sakuortuot
nūsaukumus* mainātu: vuordu, kas nav dereigs UTF-8, vuordu dekomponātā Unicode formā, vuordu ar vadeibys rokstzeimi
i vuordus, kas nu cyta atsaškir viņ ar lelūs burtu reģistru. Tod `Alt+A` ar īzeimātu *Sakuortuot nūsaukumus* jūs
puorsauc.

## Dzēšona

`F8` voi `Del` ar tukšu komandrindu dzēš atlasi piec vaicuošonys. `Shift+F8`, `Shift+Del` voi *Fails > Dzēst vīnu
failu* dzēš failu zam kursora, vīnolga kas ir atzeimōts.

![Dzēšonys lūgs, kas vaicoj, voi dzēst failu, ar īstatejumu Rekursiva dzēšona](shots/erase.svg)

- *Rekursiva dzēšona* dzēš direktorejis ar vysu, kas tymā ir, navaicojūt par kotru.
- *Puorvītuot iz atkrytni* ir radzams, ka tiek lītuota [Atkrytne](drives.md#atkrytne). Ka īzeimis nav, faili tiek dzēsti
  uz vysod.

Bez *Rekursiva dzēšona* jius vaicoj par direktoreju, kas nav tukša, i par failim, kuros nav atļuovis raksteit; iz
kotru vaicuojumu var atbiļdēt vysim palikušajim. Kurys vaicuošonys vysod tiek dareitys, nūsoka lopā
[Apstyprynuojumi](settings.md#apstyprynuojumi) īstatejumūs.

Garu dzēšonu var aiznest fonā, kai i kopiešonu.

## Atsaukšona

`Ctrl+Z` voi *Fails > Atsaukt darbeibu* atsauc pādejū failu darbeibu, a vēļreiz nuspīžūt, tū pyrms tuos, da
pīcdesmit. Jei pasoka, kū grib dareit, i vaicoj pyrms tuo.

| Darbeiba | Kū Atsaukt dora |
|---|---|
| Kopiešona, `F5` voi īlīkšona | Nūjam, kū kopiešona izveidoja, bet viņ tūs failus, kurus pēc tuo nikas naizmainēja: diskā iz Atkrytni, cytur uz vysod |
| Puorvītuošona, `F6` voi izgrīšona i īlīkšona | Puorvīta failus atpakaļ |
| Puorsaukšona, `F6`, `Alt+F6`, `Shift+F6` voi `Alt+A` | Atdūd vecūs vuordus |
| Dzēšona iz [Atkrytni](drives.md#atkrytne) | Atjauna failus nu Atkrytnis |
| `F7` jauna direktoreja | Nūjam jū, ka tā vēļ ir tukša |

Fails, kuru kopiešona voi puorvītuošona aizvītuoja, ir zaudāts uz vysod, i vaicuojums pasoka, cik tuo bejs. Dzēšonu
uz vysod, atributus i saitis atsaukt nav iespējams, ni kopiešonu, ni puorvītuošonu iz arhivu voi nu tuo. Darbeibu
saroksts pastuov, kamār Navigator naizīt, i ir kūpējs vysim failu pōrvaldnīka lūgim. Kamār komandrindā ir teksts,
`Ctrl+Z` paliek komandrindai.

## Faila atributi

`Alt+E` maina atlasis atributus. Tiek attiecynuots viņ tys, kū jius mainējit, tai ka faili, kuri atsaškir cytā, patur
sovys atškireibys. *Rekursivi* attiecynoj izmaiņu ari iz vysu, kas ir direktorejūs.

![Faila atributu lūgs lopā Režims: atļuovu bitys, oktalais režims, lītuotuojs, grupa i datums](shots/file-attributes.svg)

- *Režims* ir atļuovys: režģs ar laseit, raksteit i izpildeit eipašnīkam, grupai i cytim, tys pats kai oktals skaitlis,
  eipašnīks i grupa, datums i laiks. Režģī `R`, `W` i `X` īzeimoj vysu rindu.
- *ACL* uzskaita pīkļuves kontroles īrakstus ūtrpus režīma, i pīvīnoj, lobuoj i dzēš jūs.
- *Xattr* uzskaita paplašynuotūs atributus.
- *Karūdzeni* ir failu sistemys karūdzeni, kai nagrozomais i tikai pīvīnuojamais.

Lauks ar `?` nūzeimoj, ka faili tymā atsaškir; atstuojit jū mīrā, lai kotrs fails paliktu, kaids ir.

### ACL īraksti

*Pīvīnuot* i *Lobuot* lopā *ACL* atver vīnu īrakstu. *Tips* pasoka, voi tys nūsauc lītuotuoju voi grupu, *Vuords*
izavielej kuru, a *Atļuovys* ir *Laseit*, *Raksteit* i *Izpyld.*. *Nūklusiejuma, kū manto jauni faili* padora jū par
direktorejis nūklusiejuma īrakstu: kas tiek izveidots direktorejā, tū manto.

### Paplašynuotī atributi

*Pīvīnuot* i *Lobuot* lopā *Xattr* atver vīnu atributu, juo *Vuords* i *Vierteiba*. Vierteiba ir teksts, voi `0x`,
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

- Ka ir atlaseita vīna saite, rindā ir juos mierķis, kuru var lobuot. *Relativa saite* raksta jauno mierķi relativi pret
  saiti.
- Ka ir vairuokys, *Meklēt* i *Aizstuot ar* maina vīnu pošu kotra mierķa daļu, kas vajadzeigs, ka kūks ir puorvītuots.

*Padareit relativu* i *Padareit absolutu* puorraksta kotrys atlaseituos saitis mierķi ūtraiļ, sasnīdzūt tū pošu failu.
*Atlaseit bojuotuos saitis* atzeimoj kotru saiti panelī, kas nikur nanūruoda: tuos, kuras sarokstā ir atzeimōtys ar `!`,
ka nav ikonu.

### Vysi faila vuordi

Failam ar cītajom saitem ir vairuoki vuordi, vareit, dažādūs direktorejūs. *Fails > Saitis > Ruodeit cītuos saitis* atrūn
vysus vuordus, kuri failam zam kursora ir juo failu sistemā, i uzskaita jūs panelī, kai [Find file](panels.md#failu-meklēšona)
uzskaita atrostū; `Enter` iz `..` īt atpakaļ. Direktorejis, kuras jius navarit lasīt, tiek izlaistys, tai ka vuordu
var atrast mozuok, nakai failam ir. Detalā skota kolona *Saitis* ruoda, cik vuordu fails ir.

## Sadaleišona i apvīnuošona

*Fails > Sadaleit/apvīnuot* dorbojās ar failu zam kursora, a faila vuords nūsoka, kuru nu diveju dorbeibu tys dora.

### Sadaleišona

Kotru parostu failu sadaleja daļuos ar vuordim `NAME.001`, `NAME.002` i tai tuoļuok direktorejā, kuru nūsaucit.

![Faila sadaleišonys lūgs: kur īt daļys, daļys lelums i kontrolsummys faila īstatejums](shots/split.svg)

- *Daļys lelums* ir kotrys daļys lelums: baitu skaits voi skaitlis ar `K`, `M` voi `G`, pīmāram `100M` voi `1.44M`.
- *Raksteit kontrolsummys failu (.crc)* ari īraksta `NAME.crc`, kurā ir faila vuords, lelums i kontrolsumma. Ar jū
  apvīnuotū failu var puorbaudeit.

Fails, kas nav leluoks par vīnu daļu, netiek sadaleits. Total Commander, Double Commander i 7-Zip var apvīnuot itūs
daļys.

### Apvīnuošona

Iz daļys (`NAME.001`) voi iz komplekta `NAME.crc` komanda saliek failu atpakaļ direktorejā, kuru nūsaucit. Jei lasa
daļys pa kuortai, kamār kuo trūkst. Ar `.crc` failu jei puorbauda ari rezultatu; ka kontrolsumma nasakreit, fails
tiek paturāts i jius tiekat informāti.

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
- *Ruodeit klaidu ziņuojumus* ruoda kotru datūs atrosto klaidu.
- *Saglobuot bojuotūs failus* raksta failu ari tod, ka juo dati bejuši bojuoti.

## Kontrolsummys

Kontrolsummu sarokstā ir kotra faila jaucējsumma, lai failus vēļuok varātu puorbaudeit, voi tī naizmainēts voi
nabojuots.

![Kontrolsummu aprēķynuošonys lūgs: pīci algoritmi, vīns saroksts voi saroksts kotram failam i saroksta vuords](shots/checksums.svg)

*Fails > Kodiešona > Jaucējsummys > Aprēķinuot* aprēķynoj atzeimātū failu i vysa, kas ir atzeimātā direktorejā,
jaucējsummys.

- *Algoritms* ir *MD5*, *SHA-1*, *SHA-256*, *SHA-512* voi *BLAKE2b*.
- *Vīns saroksts vysim failim* raksta vīnu sarokstu, kura vuords ir rindā *Saroksta fails*. *Kotram failam sovs saroksts*
  raksta sarokstu blokus kotram failam.

*Puorbaudeit* lasa atzeimātūs sarokstus voi sarokstu zam kursora, vēļreiz aprēķynoj jūs nūsauktū failu jaucējsummys i
paziņoj, cik sakreit. Faili, kas nasakreit voi trūkst, tiek uzskaiteiti zam *Problemys*.

Saroksti ir tī paši, kurus raksta i puorbauda `md5sum`, `sha256sum` i jūs radi, tai ka jebkura puse var puorbaudeit
ūtrys sarokstus. Saroksta algoritmu nūsoka juo vuords, pīmāram `.sha256sum`, `.sha256` voi `SHA256SUMS`, a cytaiž
jaucējsummu garums.

## Šifriešona

*Fails > Kodiešona > Kriptografeja* šifrej i atšifrej failus ar GnuPG (`gpg`) voi `age`. Programa, kas nav īinstaleita,
ir pelēka.

![Failu šifriešonys lūgs: programa, parolis fraze voi dabuotuoju atslāgys i divi īstatejumi](shots/encryption.svg)

*Šifrēt* dorbojās ar atzeimātajim failim i vysu, kas ir atzeimātā direktorejā. Kotrs fails tiek īraksteits blokus sev
kai `NAME.gpg` voi `NAME.age`.

- *Programa* ir *GnuPG (gpg)* voi *age*.
- *Šifrēt ar* *Parolis fraze*, kuru īraksta divreiz, voi *Dabuotuoju atslāgys*. Dabuotuoji tiek atdaleiti ar tukšumim:
  gpg atslāgu ID voi pirkstu nūspīdumi, age atslāgys voi atslāgu failus. *Atslāgys...* izavielej nu gpg atslāgom.
- *ASCII teksts* raksta šifrātūs failus kai tekstu; gpg dūd jīm vuordu `NAME.asc`.
- *Dzēst originalus* nūjam kotru failu, kod juo šifrātuo kopeja ir īraksteita.

*Atšifrēt* dorbojās ar atzeimātajim šifrātajim failim voi ar failu zam kursora i raksta kotru atpakaļ blokus sev ar
vuordu bez golotnis. Paroli vaicoj tik tod, ka failam tuos vajag, i vīnu reizi vysim.

## Teksta puorveiduošona

*Fails > Kodiešona > Teksta puorveiduošona* puorraksta atzeimātūs teksta failus voi failu zam kursora cytā kodiejumā
voi ar cytom rindu beigom. Kotrs fails tiek mainits tai pat vītā.

![Teksta failu puorveiduošonys lūgs: kodiejums, kurā raksteit, kai lasīt cytus failus i rindu beigys](shots/convert-text.svg)

- *Kodiejums* ir kodiejums, kurā faili tiek īrakstīti.
- *Na-UTF-8 laseit kai* ir kodiejums, kuru pīņem failam, kas nav UTF-8 i kuram nav baitu secības zeimis. Ka nikas nav
  izavielāts, tuods fails tiek atstuots mīrā.
- *Rindu beigys*: *Atstuot kai ir*, *LF (Unix)*, *CRLF (DOS, Windows)* voi *CR (vacais Mac)*.
- *Saglobuot failu laikus* dūd kotram puorraksteitajam failam tū laiku, kuru tys bejs.

Fails, kas izaruoda ūtrejs, fails, kura tekstu izavielātais kodiejums navar īrakstīt, i ļuti leļš fails tiek atstuoti
mīrā, i jius tiekat informāti, kapēc. Fails, kas izguotu namainēts, netiek raksteits.

## Attaiseišona ar

*Fails > Attaiseit ar* atver failu zam kursora vīnā nu dorbavērsmys lītuotnem, kuru izavielej nu saroksta ar tom, kas
dorbojās ar juo tipu, i pyrmū pastuovīgū.

- *Cytys lītuotnis* uzskaita vysys cytys īinstaleitūs lītuotnis.
- *Īstateit nūklusātū* izavielej lītuotni, kurā šys tips atvērsīs nu tuo laika, i nikuo naattaisa.
- *Komanda...* vaicoj pōc sovys komandrindys. `!.!` tymā nūzeimoj failu; bez tuo faila vuords īt golā. Komanda
  struoduoj konsolē, i kotram paplašynuojumam ir lītuotūs komandu vāsture.

Tai vajag dorbavērsmys `gio` voi KDE reikus; sk. *Dorbavērsma: sējumi, saitis, failu attaiseišona* lopā
[Sakari](settings.md#sakari) īstatejumūs. Fails serverī tiek pyrma atnests. Kū lītuotne izmaina, tys netiek syuteits
atpakaļ; kū izmaina *Komanda...*, tys tiek syuteits, kod komanda beidzās.

`Enter` iz faila, kuru nivīns īraksts `extensions.ini` najam, ari atver tū dorbavērsmys lītuotnē, kamār ir īzeimots
*Cytus failus dorbavērsmā* lopā [Failu paneli](settings.md#failu-paneli).

## Drukuošona

`Ctrl+F9` voi *Fails > Drukuot* drukoj atlaseitūs failus piec vaicuošonys. Tī īt iz sistemys printeri ar `lp`, voi
`lpr`, ka `lp` nav, kuri drukoj iz `$PRINTER` voi nūklusiejuma printeri. Direktorejis tiek izlaistys, i kotram failam
atzeime tiek nūjimta, kod tys ir aizgojs iz printeri. Redaktors drukoj sovu tekstu ar `F8`.
