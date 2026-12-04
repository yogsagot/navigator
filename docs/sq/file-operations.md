# Veprimet me skedarë

Kopjimi, zhvendosja, lidhja, ndarja dhe kodimi punojnë mbi përzgjedhjen: skedarët e shënuar të panelit aktiv, ose
skedarin nën kursor kur nuk është shënuar asnjë. Shumica hapen mbi dosjen e panelit tjetër si vend ku vihet
rezultati.

## Kopjo dhe zhvendos

`F5` kopjon përzgjedhjen dhe `F6` e riemërton ose e zhvendos. Të dyja hapin të njëjtën kuti: një rresht që thotë
ku të shkojë, mënyrat e kopjimit dhe katër opsione.

![Kutia Kopjo: ku të kopjohet, çfarë të bëhet me skedarët që ekzistojnë tashmë dhe katër opsione](shots/copy.svg)

### Ku të shkojë

Ajo që shkruani në rresht përcakton se çfarë ndodh:

| Shkruani | Çfarë do të thotë |
|---|---|
| Një dosje që ekziston, ose një emër që mbaron me `/` | Skedarët shkojnë në atë dosje |
| Një emër me `*` ose `?` | Çdo skedar riemërtohet sipas asaj maske, aty ku shkon |
| Çdo emër tjetër, me një skedar të zgjedhur | Emri i ri i skedarit |
| Çdo emër tjetër, me disa skedarë të zgjedhur | Një dosje që krijohet dhe ku kopjohet |

Një maskë zbatohet veçmas te emri dhe te prapashtesa: `*.bak` i jep çdo skedari prapashtesën `bak`. Një maskë pa
pikë mbulon gjithë emrin, kështu që `*` e mban çdo emër siç është.

`F10`, ose butoni *Pema*, e zgjedh dosjen nga një pemë. `Down` në rresht hap historikun e vendeve ku keni kopjuar
më parë.

### Çfarë të bëhet me skedarët që ekzistojnë tashmë

| Mënyra | Çfarë bën |
|---|---|
| *Mbishkruaj të gjithë ekzistuesit* | I zëvendëson pa pyetur |
| *Shto te të gjithë ekzistuesit* | E shton çdo skedar në fund të atij që ndodhet tashmë atje |
| *Pyet para mbishkrimit* | Pyet për secilin. Përgjigjja mund të vlejë për të gjithë të tjerët |
| *Kapërce të gjithë ekzistuesit* | I lë të paprekur dhe kopjon të tjerët |
| *Rifresko të vjetrit* | E zëvendëson një skedar vetëm kur ai që kopjohet është më i ri |

Kur pyet, *Riemërto* ju lejon t'i jepni kopjes një emër tjetër në vend të kësaj.

### Opsionet

- *Kontrollo hapësirën e lirë* ndalon para kopjimit kur objektivi ka shumë pak vend.
- *Ruaj atributet* i mban lejet, pronarin dhe kohët te kopjet. Ajo që nuk mund të mbahej raportohet; vetë kopjimi
  prapë ia del.
- *Ndiq lidhjet* kopjon atë që tregon një lidhje, jo vetë lidhjen.
- *Fshi burimin* i fshin origjinalet pasi të jenë kopjuar, gjë që e kthen kopjimin në zhvendosje.

Mënyra dhe opsionet mbahen mend derisa të dilni nga Navigator.

### Gjatë ekzekutimit

Kutia e ecurisë shfaq shpejtësinë dhe kohën e mbetur. *Sfondi* e dërgon kopjimin në plan të dytë që të vazhdoni
punën: një përqindje shfaqet në shiritin e menysë, dhe një klikim mbi të e sjell kutinë përsëri. Nëse kopjimi ka
një pyetje ndërkohë që është larg, përqindja shfaq një `?` dhe pret ju. *Ndal* pyet para se ta braktisë kopjimin.

Skedarët që u kopjuan e humbin shënimin; skedarët që u kapërcyen e mbajnë.

`Ctrl+Z` e kthen kopjimin prapa; shihni [Zhbëj](#zhbëj).

## Krijo një dosje

`F7` krijon një dosje në panelin aktiv. Shkruani një shteg si `a/b/c` për të krijuar çdo dosje në rrugë, ose disa
emra të ndarë me `;` për të krijuar disa.

![Kutia Krijo dosje, me një rresht për emrin](shots/make-directory.svg)

## Riemërtim i shpejtë

`Shift+F6`, ose *Skedar > Mjete riemërtimi > Riemërtim i shpejtë*, kërkon në një kuti të vogël emrin e ri të
skedarit nën kursor. Ai riemërton një skedar aty ku është; për të zhvendosur një skedar, ose për të riemërtuar
disa sipas një maske, përdorni `F6`.

## Riemërtim i shumëfishtë

`Alt+A`, ose *Skedar > Mjete riemërtimi > Riemërtim i shumëfishtë*, riemërton skedarët e shënuar sipas një modeli.
Lista në gjysmën e poshtme shfaq çdo emër të ri para se të bëhet ndonjë gjë, dhe rreshti poshtë saj thotë çfarë
nuk shkon kur një emër nuk mund të përdoret: një emër bosh, një emër me `/` brenda, dy skedarë me të njëjtin emër,
ose një emër që është zënë tashmë.

![Kutia Riemërtim i shumëfishtë: maskat, kërkimi dhe zëvendësimi, opsionet, numëruesi dhe lista e emrave të vjetër e të rinj](shots/multi-rename.svg)

Një emër i ri bëhet në tre hapa.

**Maskat.** *Maska e emrit* ndërton emrin dhe *Maska e prapashtesës* prapashtesën. Teksti merret siç është, dhe një
vendmbajtës në kllapa katrore zëvendësohet:

| Vendmbajtësi | Zëvendëson |
|---|---|
| `[N]` | Emrin e vjetër pa prapashtesën |
| `[N3]` | Karakterin e tij të tretë |
| `[N2-5]` | Karakteret e tij nga i dyti te i pesti |
| `[N2-]` | Nga i dyti e tutje |
| `[N2,4]` | Katër karaktere nga i dyti |
| `[N-3-]` | Tri të fundit |
| `[E]` | Prapashtesën e vjetër, të prerë në të njëjtat mënyra |
| `[P]` | Emrin e dosjes ku ndodhet skedari, të prerë në të njëjtat mënyra |
| `[C]` | Një numërues, nga *Numëruesi*, *Hapi* dhe *Shifrat* |
| `[C10+5:3]` | Një numërues që fillon në 10, hap me hap nga 5 dhe ka tri shifra: 010, 015, 020 |
| `[Y]` `[M]` `[D]` `[h]` `[m]` `[s]` | Datën dhe orën e ndryshimit të skedarit |
| `[[]` `[]]` | Një `[` dhe një `]` |

Një maskë e prapashtesës e zbrazët e lë emrin pa pikë.

**Kërkimi dhe zëvendësimi.** *Kërko* dhe *Zëvendëso me* punojnë mbi gjithë emrin që bënë maskat.

- *Shprehje e rregullt* e merr kërkimin si shprehje të rregullt; zëvendësimi mund të përdorë atëherë `\1` për një
  grup.
- *Dallo madhësinë* dallon shkronjat e mëdha nga të voglat.
- *Vetëm 1 përputhje* zëvendëson një përputhje në çdo emër, jo të gjitha.

**Shkronjat.** *Pa ndryshim*, *të vogla*, *TË MËDHA*, *Çdo Fjalë* ose *Vetëm e para*.

*Pastro emrat* i ndreq emrat para tre hapave: bajtet që nuk janë UTF-8 lexohen në *Faqja e kodit* që zgjidhni,
karakteret e kontrollit bëhen `_`, dhe emrat në një dosje që ndryshojnë vetëm nga shkronjat e mëdha e të vogla
numërohen.

Një skedar emri i të cilit del i njëjtë lihet i paprekur. Emrat që këmbehen mes skedarëve, `a` në `b` dhe `b` në
`a`, riemërtohen saktë.

### Emra që kanë nevojë për pastrim

*Skedar > Mjete riemërtimi > Përzgjidh emrat e këqij* shënon çdo skedar në panel emrin e të cilit do ta ndryshonte
*Pastro emrat*: një emër që nuk është UTF-8 i vlefshëm, një i shkruar në formë të dekomponuar të Unicode, një me
karakter kontrolli brenda, dhe emra që dallojnë nga një tjetër vetëm nga shkronjat e mëdha. Pastaj `Alt+A` me
*Pastro emrat* të shënuar i riemërton.

## Fshi

`F8`, ose `Del` me rreshtin e komandave bosh, fshin përzgjedhjen pasi pyet. `Shift+F8`, `Shift+Del` ose *Skedar >
Fshi një skedar* fshin skedarin nën kursor cilido qoftë që është shënuar.

![Kutia Fshi që pyet nëse të fshihet një skedar, me opsionin Fshirje rekursive](shots/erase.svg)

- *Fshirje rekursive* fshin dosjet me gjithçka brenda tyre pa pyetur për secilën.
- *Në kosh* shfaqet kur [Koshi](drives.md#koshi) është në përdorim. Pa e shënuar, skedarët fshihen përgjithmonë.

Pa *Fshirje rekursive* pyeteni për një dosje që nuk është bosh, dhe për skedarë që nuk mund t'i shkruani; çdo
pyetje mund t'i përgjigjet të gjithë të tjerave. Cilat pyetje bëhen fare caktohet në faqen
[Konfirmimet](settings.md#konfirmimet) të cilësimeve.

Një fshirje e gjatë mund të dërgohet në sfond, si një kopjim.

## Zhbëj

`Ctrl+Z`, ose *Skedar > Zhbëj veprimin*, e merr prapa veprimin e fundit me skedarë, dhe kur e shtypni sërish atë
para tij, deri në pesëdhjetë. Ai thotë çfarë do të bëjë dhe pyet më parë.

| Veprimi | Çfarë bën Zhbëj |
|---|---|
| Një kopjim, `F5` ose një ngjitje | Heq atë që bëri kopjimi, por vetëm skedarët që asgjë nuk i ka ndryshuar që atëherë: në Kosh në disk, përgjithmonë gjetkë |
| Një zhvendosje, `F6` ose një prerje dhe ngjitje | I zhvendos skedarët prapa |
| Një riemërtim, `F6`, `Alt+F6`, `Shift+F6` ose `Alt+A` | Kthen emrat e vjetër |
| Fshirja në [Kosh](drives.md#koshi) | Rikthen skedarët nga Koshi |
| Dosja e re e `F7` | E heq, nëse është ende bosh |

Një skedar që e zëvendësoi një kopjim ose një zhvendosje humbet përgjithmonë, dhe pyetja thotë sa ishin. Fshirja
përgjithmonë, atributet dhe lidhjet nuk mund të merren prapa, as një kopjim ose zhvendosje drejt ose nga një
arkiv. Lista e veprimeve zgjat derisa Navigator del dhe ndahet nga çdo dritare e menaxherit të skedarëve. Kur
rreshti i komandave ka tekst brenda, `Ctrl+Z` i lihet rreshtit të komandave.

## Atributet e skedarit

`Alt+E` ndryshon atributet e përzgjedhjes. Zbatohet vetëm ajo që ndryshoni, kështu që skedarët që dallojnë në
mënyra të tjera i mbajnë dallimet e tyre. *Rekursiv* e zbaton ndryshimin edhe mbi gjithçka brenda dosjeve.

![Kutia Atributet e skedarit në faqen Mënyra: bitet e lejeve, mënyra oktale, përdoruesi, grupi dhe data](shots/file-attributes.svg)

- *Mënyra* ka lejet: një rrjetë leximi, shkrimi dhe ekzekutimi për pronarin, grupin dhe të tjerët, e njëjta si një
  numër oktal, pronarin dhe grupin, dhe datën e orën. Në rrjetë `R`, `W` dhe `X` shënojnë një rresht të tërë.
- *ACL* liston hyrjet e kontrollit të aksesit përtej mënyrës, dhe i shton, i redakton e i heq.
- *Xattrs* liston atributet e zgjeruara.
- *Flamujt* ka flamujt e sistemit të skedarëve, si i pandryshueshëm dhe vetëm-shtim.

Një kuti që shfaq `?` do të thotë që skedarët dallojnë aty; lëreni të paprekur për ta mbajtur çdo skedar siç është.

### Hyrjet ACL

*Shto* dhe *Redakto* në faqen *ACL* hapin një hyrje. *Lloji* thotë nëse emërton një përdorues ose një grup, *Emri*
zgjedh cilin, dhe *Lejet* janë *Lexim*, *Shkrim* dhe *Ekzek*. *Parazgjedhje, e trashëgojnë të rejat* e bën atë një
hyrje parazgjedhëse të një dosjeje: ajo që krijohet brenda dosjes e trashëgon.

### Atributet e zgjeruara

*Shto* dhe *Redakto* në faqen *Xattrs* hapin një atribut, *Emri* dhe *Vlera* e tij. Një vlerë është tekst, ose `0x`
e ndjekur nga shifra heksadecimale, ose `0s` e ndjekur nga base64. Thonjëzat rreth një vlere e mbajnë tekst.

## Lidhjet

`Shift+F5` krijon lidhje për përzgjedhjen në dosjen që emërtoni.

![Kutia Krijo lidhje: ku shkon lidhja, simbolike ose e fortë, dhe opsioni Lidhje relative](shots/links.svg)

- *Lidhje simbolike* krijon një skedar të vogël që mban shtegun e origjinalit. Mund të tregojë një dosje, dhe një
  disk tjetër.
- *Lidhje e fortë* i jep një skedari një emër të dytë. Funksionon vetëm për skedarë, dhe vetëm në të njëjtin
  sistem skedarësh.
- *Lidhje relative* e shkruan shtegun relativ ndaj lidhjes, kështu që lidhja dhe origjinali mund të zhvendosen
  bashkë. Zbatohet vetëm për lidhjet simbolike.

*Skedar > Lidhjet* ka më shumë: redaktimin e vendit ku tregon një lidhje, bërjen e lidhjeve relative ose absolute,
shënimin e lidhjeve të prishura, dhe shfaqjen e çdo emri që ka një skedar me lidhje të forta.

### Ndryshimi i vendit ku tregojnë lidhjet

*Skedar > Lidhjet > Redakto objektivin e lidhjes* ndryshon lidhjet simbolike të zgjedhura.

- Me një lidhje të zgjedhur, një rresht mban objektivin e saj për ta redaktuar. *Lidhje relative* e shkruan
  objektivin e ri relativ ndaj lidhjes.
- Me disa, *Kërko* dhe *Zëvendëso me* ndryshojnë të njëjtën pjesë të çdo objektivi, çka i duhet një peme që u
  zhvendos.

*Bëje relative* dhe *Bëje absolute* e rishkruajnë objektivin e secilës lidhje të zgjedhur në mënyrën tjetër, duke
arritur te i njëjti skedar. *Përzgjidh lidhjet e prishura* shënon çdo lidhje në panel që nuk tregon asgjëkundi:
ato të shënuara me `!` në listim kur ai nuk shfaq ikona.

### Çdo emër i një skedari

Një skedar me lidhje të forta ka disa emra, ndoshta në dosje të ndryshme. *Skedar > Lidhjet > Shfaq lidhjet e
forta* gjen çdo emër që ka skedari nën kursor në sistemin e tij të skedarëve dhe i liston në panel, siç liston
[Gjej skedar](panels.md#gjetja-e-skedarëve) atë që gjeti; `Enter` mbi `..` kthehet prapa. Dosjet që nuk keni të drejtë t'i
lexoni anashkalohen, kështu që mund të gjenden më pak emra se sa ka skedari. Kolona *Lidhjet* e pamjes së
detajuar shfaq sa emra ka një skedar.

## Ndaj dhe bashko

*Skedar > Ndaj/bashko* punon mbi skedarin nën kursor, dhe emri i skedarit vendos cilën nga të dyja bën.

### Ndarja

Çdo skedar i zakonshëm ndahet në pjesë me emra `EMRI.001`, `EMRI.002` e kështu me radhë, në dosjen që emërtoni.

![Kutia Ndaj skedarin: ku shkojnë pjesët, madhësia e një pjese dhe opsioni i skedarit të kontrollit](shots/split.svg)

- *Madh. pjese* është madhësia e secilës pjesë: një numër bajtesh, ose një numër i ndjekur nga `K`, `M` ose `G`,
  si `100M` ose `1.44M`.
- *Shkruaj skedarin e kontrollit (.crc)* shkruan edhe `EMRI.crc`, që mban emrin, madhësinë dhe shumën e kontrollit
  të skedarit. Me të, skedari i bashkuar mund të kontrollohet.

Një skedar jo më i madh se një pjesë nuk ndahet. Total Commander, Double Commander dhe 7-Zip mund t'i bashkojnë
këto pjesë.

### Bashkimi

Mbi një pjesë (`EMRI.001`) ose mbi `EMRI.crc` të një grupi, komanda e vë skedarin përsëri bashkë në dosjen që
emërtoni. Ajo i lexon pjesët me radhë derisa mungon njëra. Me një skedar `.crc` kontrollon edhe rezultatin; nëse
shuma e kontrollit nuk përputhet, skedari mbahet dhe ju njoftohet.

## Kodimi dhe dekodimi UU

Kodimi UU e kthen çdo skedar në tekst të thjeshtë që mund të dërgohet aty ku lejohet vetëm tekst.

### Kodimi

`Ctrl+F7` e kodon skedarin nën kursor në `EMRI.uue`. Një skedar i madh shkruhet në seksione, nga një skedar për
secilin.

![Kutia Kodo UU: skedari për të shkruar, parashtesat, niveli i kontrollit, rreshtat për seksion dhe fundet e rreshtave](shots/uu-encode.svg)

- *Parashtesat* shtojnë rreshta para të dhënave: datën dhe orën e skedarit, tabelën e karaktereve të përdorur dhe
  statistika.
- *Niveli i kontrollit* shton shuma kontrolli që dëmtimi të gjendet gjatë dekodimit: asnjë, e gjithë skedarit, e
  secilit seksion, e secilit rresht, ose ajo 64-bitëshe.
- *Rreshta për seksion* është sa rreshta të dhënash hyjnë në një seksion.
- *Formati i skedarit* zgjedh si mbarojnë rreshtat: si në DOS, ose si në UNIX.

### Dekodimi

`Ctrl+F8` e dekodon skedarin nën kursor në dosjen që emërtoni. Një skedar mund të mbajë disa skedarë të koduar dhe
seksionet e tyre në çfarëdo radhe.

- *Kontrollo ekzistuesit* pyet para se të zëvendësojë një skedar që ndodhet tashmë atje.
- *Shfaq mesazhet e gabimeve* shfaq çdo gabim të gjetur në të dhëna.
- *Ruaj skedarët e prishur* shkruan një skedar edhe kur të dhënat e tij ishin të dëmtuara.

## Shumat e kontrollit

Një listë shumash kontrolli mban një përmbledhje për çdo skedar, që skedarët të kontrollohen më vonë për dëmtim ose
ndryshim.

![Kutia Llogarit shumat e kontrollit: pesë algoritme, një listë ose një listë për skedar, dhe emri i listës](shots/checksums.svg)

*Skedar > Kodimi > Shumat e kontrollit > Llogarit* bën hash për skedarët e shënuar, dhe gjithçka brenda një dosjeje
të shënuar.

- *Algoritmi* është *MD5*, *SHA-1*, *SHA-256*, *SHA-512* ose *BLAKE2b*.
- *Një listë për të gjithë* shkruan një listë të vetme, të emërtuar në rreshtin *Skedari listë*. *Çdo skedar listën
  e vet* shkruan një listë pranë çdo skedari.

*Verifiko* i lexon listat e shënuara, ose listën nën kursor, i bën hash sërish skedarët që ato emërtojnë dhe
raporton sa u përputhën. Skedarët që nuk u përputhën, ose mungojnë, listohen nën *Problemet*.

Listat janë ato që shkruajnë e kontrollojnë `md5sum`, `sha256sum` dhe të afërmit e tyre, kështu që secila anë mund
të verifikojë tjetrën. Algoritmi i një liste njihet nga emri i saj, si `.sha256sum`, `.sha256` ose `SHA256SUMS`, e
përndryshe nga gjatësia e përmbledhjeve të saj.

## Enkriptimi

*Skedar > Kodimi > Enkriptimi* enkripton e dekripton skedarë me GnuPG (`gpg`) ose `age`. Një program që nuk është i
instaluar është gri.

![Kutia Enkripto skedarët: programi, një fraza-kalim ose çelësat e marrësve, dhe dy opsione](shots/encryption.svg)

*Enkripto* punon mbi skedarët e shënuar, dhe gjithçka brenda një dosjeje të shënuar. Çdo skedar shkruhet pranë
vetes si `EMRI.gpg` ose `EMRI.age`.

- *Programi* është *GnuPG (gpg)* ose *age*.
- *Enkripto për* një *Fraza-kalim*, të shkruar dy herë, ose për *Çelësat e marrësve*. Marrësit ndahen me hapësira:
  ID-të ose gjurmët e çelësave për gpg, çelësa ose skedarë çelësash për age. *Çelësat* zgjedh nga çelësat e gpg.
- *ASCII armor* i shkruan skedarët e enkriptuar si tekst; gpg i emërton `EMRI.asc`.
- *Fshi origjinalet* e heq çdo skedar sapo të jetë shkruar kopja e tij e enkriptuar.

*Dekripto* punon mbi skedarët e enkriptuar të shënuar, ose atë nën kursor, dhe e shkruan secilin prapa pranë vetes
me emrin e tij pa mbarimin. Fraza-kalim kërkohet vetëm kur një skedar ka nevojë për të, dhe një herë për të gjithë.

## Konverto tekstin

*Skedar > Kodimi > Konverto tekstin* i rishkruan skedarët e tekstit të shënuar, ose atë nën kursor, në një kodim
tjetër ose me fundet e tjera të rreshtave. Çdo skedar ndryshohet në vend.

![Kutia Konverto skedarë teksti: kodimi për të shkruar, si të lexohen skedarët e tjerë dhe fundet e rreshtave](shots/convert-text.svg)

- *Kodimi* është kodimi në të cilin shkruhen skedarët.
- *Lexo jo-UTF-8 si* është kodimi i supozuar për një skedar që nuk është UTF-8 dhe nuk ka shenjë të radhës së
  bajteve. Pa asnjë të zgjedhur, një skedar i tillë lihet i paprekur.
- *Fundet e rreshtave*: *Të çdo rreshti*, *LF (Unix)*, *CRLF (DOS, Windows)* ose *CR (Mac klasik)*.
- *Mbaj kohët* i jep çdo skedari të rishkruar kohën që kishte.

Një skedar që duket binar, një teksti i të cilit nuk mund ta shkruajë kodimi i zgjedhur, dhe një skedar shumë i
madh lihen të paprekur, dhe ju thuhet pse. Një skedar që do të dilte i pandryshuar nuk shkruhet.

## Hap me

*Skedar > Hap me* e hap skedarin nën kursor në një nga aplikacionet e desktopit, të zgjedhur nga një listë e atyre
që trajtojnë llojin e tij, i zakonshmi i pari.

- *Aplikacione të tjera* liston çdo aplikacion tjetër të instaluar.
- *Bëje parazgjedhje* zgjedh aplikacionin në të cilin hapet lloji tash e tutje, dhe nuk hap asgjë.
- *Komandë* kërkon një rresht komande tuajin. `!.!` brenda tij zëvendëson skedarin; pa të, emri i skedarit vihet në
  fund. Komanda ekzekutohet në konsolë, dhe çdo prapashtesë mban një historik të komandave të përdorura.

Kërkon `gio` të desktopit ose mjetet e KDE-së; shihni *Integrimi me desktopin* në faqen
[Komunikimet](settings.md#komunikimet) të cilësimeve. Një skedar në një server merret më parë. Ajo që ndryshon një
aplikacion nuk dërgohet prapa; ajo që ndryshon një *Komandë* dërgohet, sapo komanda mbaron.

`Enter` mbi një skedar që nuk e merr asnjë zë në `extensions.ini` e hap edhe ai në aplikacionin e desktopit, kur
*Skedarët e tjerë në desktop* është i shënuar në faqen [Panelet e skedarëve](settings.md#panelet-e-skedarëve).

## Shtyp

`Ctrl+F9`, ose *Skedar > Shtyp*, i shtyp skedarët e zgjedhur pasi pyet. Ata shkojnë te printeri i sistemit përmes
`lp`, ose `lpr` aty ku nuk ka `lp`, që shtypin në `$PRINTER` ose në printerin parazgjedhës. Dosjet anashkalohen, dhe
çdo skedar e humbet shënimin sapo të jetë dërguar te printeri. Redaktuesi e shtyp tekstin e tij me `F8`.
