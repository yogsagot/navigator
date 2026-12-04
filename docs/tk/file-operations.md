# Faýl amallary

Göçürmek, süýşürmek, baglanyşyk döretmek, bölmek we kodlamak amallary saýlaýyşda işleýär: işjeň panelde bellenen faýllarda ýa-da hiç zat bellenmedik bolsa kursordaky faýlda. Olaryň köpüsi netijäni goýmaly ýer hökmünde beýleki paneliň bukjasyny hödürläp açylýar.

## Göçürmek we süýşürmek

`F5` saýlaýyşy göçürýär, `F6` bolsa adyny üýtgedýär ýa-da süýşürýär. Ikisi hem şol bir gutyny açýar: nirä diýen setir, göçürme tertipleri we dört parametr.

![Göçürme gutusy: nirä göçürmeli, eýýäm bar bolan faýllar bilen näme etmeli we dört parametr](shots/copy.svg)

### Nirä

Setire ýazanyňyz näme boljagyny kesgitleýär:

| Ýazýanyňyz | Manysy |
|---|---|
| Bar bolan bukja ýa-da `/` bilen gutarýan at | Faýllar şol bukja gidýär |
| `*` ýa-da `?` bar at | Her faýlyň ady barjak ýerinde şol maska boýunça üýtgedilýär |
| Başga at, bir faýl saýlanan bolsa | Faýlyň täze ady |
| Başga at, birnäçe faýl saýlanan bolsa | Döredilmeli we içine göçürilmeli bukja |

Maska atyna we giňeltmesine aýratyn ulanylýar: `*.bak` her faýla `bak` giňeltmesini berýär. Nokatsyz maska ady bütinleý gurşaýar, şonuň üçin `*` her atyň öz görnüşinde galmagyny üpjün edýär.

`F10` ýa-da *Agaç* düwmesi bukjany agaçdan saýlaýar. Setirde `Down` öň göçüren ýeriňiziň taryhyny açýar.

### Eýýäm bar bolan faýllar bilen näme etmeli

| Tertip | Näme edýär |
|---|---|
| *Bar bolan ähli faýllaryň üstünden ýazmak* | Olary soramazdan çalyşýar |
| *Bar bolan ähli faýllara goşmak* | Her faýly eýýäm bar bolanyň ahyryna goşýar |
| *Üstünden ýazmak barada soramak* | Her biri barada soraýar. Jogap galanlarynyň hemmesine hem ulanylyp bilner |
| *Bar bolan ähli faýllary geçmek* | Olara degmeýär we beýlekilerini göçürýär |
| *Köne faýllary täzelemek* | Faýly diňe göçürilýäni täze bolsa çalyşýar |

Ol soranda, *Adyny üýtgetmek* göçürmä başga at bermäge mümkinçilik berýär.

### Parametrler

- *Diskdäki boş ýeri barlamak* maksatda ýer az bolsa göçürmezden öň durýar.
- *Atributlary saklamak* göçürmelerde rugsatlary, eýesini we wagtlary saklaýar. Saklanyp bilinmedigi habar berilýär; göçürmäniň özi üstünlikli gutarýar.
- *Baglanyşyga eýer* baglanyşygyň özüni däl, onuň görkezýän zadyny göçürýär.
- *Çeşmäni pozmak* göçürilenden soň asyl nusgalary pozýar, ýagny göçürmäni süýşürmä öwürýär.

Tertip we parametrler Navigator-dan çykýançaňyz ýadyňda saklanýar.

### Işleýän wagty

Ösüş gutusy tizligi we galan wagty görkezýär. *Fon* göçürmäni gizläp goýýar, şeýdip işlemegi dowam etdirip bilersiňiz: menýu zolagynda göterim peýda bolýar, ony basyňyz — gutu gaýdyp gelýär. Göçürmäniň arkasynda soragy bar bolsa, göterim `?` görkezýär we sizi garaşýar. *Duruzmak* göçürmäni taşlamazdan öň soraýar.

Göçürilen faýllaryň belgileri aýrylýar; geçilen faýllaryň belgileri galýar.

`Ctrl+Z` göçürmäni yzyna alýar; seret: [Yzyna almak](#yzyna-almak).

## Bukja döretmek

`F7` işjeň panelde bukja döredýär. `a/b/c` ýaly ýol ýazsaňyz, ýolda näçe bukja bar bolsa hemmesi döredilýär, ýa-da `;` bilen bölünen birnäçe at ýazsaňyz, birnäçe bukja döredilýär.

![Bukja döretmek gutusy, at üçin setir bilen](shots/make-directory.svg)

## Çalt at üýtgetmek

`Shift+F6` ýa-da *Faýl > At üýtgetmek gurallary > Çalt at üýtgetmek* kursordaky faýlyň täze adyny kiçi gutuda soraýar. Ol bir faýlyň adyny ýerinde üýtgedýär; faýly süýşürmek ýa-da birnäçesiniň adyny maska boýunça üýtgetmek üçin `F6` ulanyň.

## Köp faýlyň adyny üýtgetmek

`Alt+A` ýa-da *Faýl > At üýtgetmek gurallary > Köp faýlyň adyny üýtgetmek* bellenen faýllaryň atlaryny bir nagyş boýunça üýtgedýär. Aşaky ýarymdaky sanaw hiç zat edilmänkä her täze ady görkezýär, onuň aşagyndaky setir bolsa at ulanylyp bilinmese näme nädogrydygyny aýdýar: boş at, `/` bar at, iki faýla berlen bir at ýa-da eýýäm eýelenen at.

![Köp faýlyň adyny üýtgetmek gutusy: maskalar, gözleg we çalyşdyrma, parametrler, hasaplaýjy we köne we täze atlaryň sanawy](shots/multi-rename.svg)

Täze at üç ädimde emele gelýär.

**Maskalar.** *At maskasy* ady, *Giňeltme maskasy* giňeltmäni gurýar. Tekst öz-özi ýaly alynýar, inedördül ýaýyň içindäki ýer tutujy bolsa çalyşylýar:

| Ýer tutujy | Nämäni aňladýar |
|---|---|
| `[N]` | Köne ady, giňeltmesiz |
| `[N3]` | Onuň üçünji nyşany |
| `[N2-5]` | Onuň ikinjiden bäşinji nyşanyna çenli |
| `[N2-]` | Ikinji nyşandan başlap |
| `[N2,4]` | Ikinjiden başlap dört nyşan |
| `[N-3-]` | Soňky üç nyşan |
| `[E]` | Köne giňeltme, şol usullar bilen kesilýär |
| `[P]` | Faýlyň duran bukjasynyň ady, şol usullar bilen kesilýär |
| `[C]` | *Hasaplaýjy*, *Ädim* we *Sanlar* boýunça hasaplaýjy |
| `[C10+5:3]` | 10-dan başlaýan, 5 ädimli we üç sanly hasaplaýjy: 010, 015, 020 |
| `[Y]` `[M]` `[D]` `[h]` `[m]` `[s]` | Faýlyň üýtgedilen senesi we wagty |
| `[[]` `[]]` | `[` we `]` |

Boş giňeltme maskasy ady nokatsyz goýýar.

**Gözleg we çalyşdyrma.** *Gözlenýän* we *Çalyşýan* maskalaryň döreden bütin adynda işleýär.

- *Regulýar aňlatma* gözlegi regulýar aňlatma hökmünde alýar; çalyşýan ýerde topar üçin `\1` ulanyp bolýar.
- *Registre duýgur* baş harplary kiçi harplardan tapawutlandyrýar.
- *Diňe ilkinji gabat gelme* her adyň diňe bir gabat gelmesini çalyşýar, hemmesini däl.

**Registr.** *Üýtgedilmedik*, *kiçi*, *BAŞ*, *Sözler Baş Harpdan* ýa-da *Diňe ilkinjisi*.

*Atlary arassalamak* üç ädimden öň atlary düzedýär: UTF-8 bolmadyk baýtlar saýlanan *Kod sahypasy* boýunça okalýar, dolandyryş nyşanlary `_` bolýar, bir bukjada diňe registri bilen tapawutlanýan atlara belgi goşulýar.

Ady üýtgemeýän faýla degilmeýär. Faýllaryň arasynda çalyşýan atlar, `a`-dan `b`-ä we `b`-den `a`-a, dogry üýtgedilýär.

### Arassalamaly atlar

*Faýl > At üýtgetmek gurallary > Zaýa atlary saýlamak* paneldäki adyny *Atlary arassalamak* üýtgeder ýaly her faýly belleýär: dogry UTF-8 bolmadyk at, dargadylan Unicode görnüşinde ýazylan at, dolandyryş nyşany bar at we başga bir at bilen diňe baş harplary boýunça tapawutlanýan atlar. Soňra *Atlary arassalamak* bellenen `Alt+A` olary üýtgedýär.

## Pozmak

`F8` ýa-da komanda setiri boş bolanda `Del` soraglardan soň saýlaýyşy pozýar. `Shift+F8`, `Shift+Del` ýa-da *Faýl > Bir faýly pozmak* nämäniň bellenendigine garamazdan kursordaky faýly pozýar.

![Faýly pozmalymy diýip soraýan Pozmak gutusy, Rekursiw pozmak parametri bilen](shots/erase.svg)

- *Rekursiw pozmak* bukjalary içindäkileri bilen, her biri barada soramazdan pozýar.
- *Sebede süýşürmek* [Sebet](drives.md#sebet) ulanylanda görkezilýär. Bellik aýrylsa, faýllar hemişelik pozulýar.

*Rekursiw pozmak* bolmasa, boş bolmadyk bukja we ýazyp bolmaýan faýllar barada soralýar; her soraga galanlarynyň hemmesi üçin jogap berip bolýar. Haýsy soraglaryň berilýändigi sazlamalaryň [Tassyklamalar](settings.md#tassyklamalar) sahypasynda kesgitlenýär.

Uzak pozmagy göçürme ýaly fona iberip bolýar.

## Yzyna almak

`Ctrl+Z` ýa-da *Faýl > Faýl hereketini yzyna almak* soňky faýl amalyny yzyna alýar, ony ýene bassaňyz ondan öňküsini, elli çenli. Ol nämäni etjekdigini aýdýar we öňürti soraýar.

| Amal | Yzyna almak näme edýär |
|---|---|
| Göçürme, `F5` ýa-da goýmak | Göçürmäniň döreden zatlaryny aýyrýar, ýöne diňe şondan bäri hiç zat üýtgemedik faýllary: diskde Sebede, başga ýerde hemişelik |
| Süýşürme, `F6` ýa-da kesip goýmak | Faýllary yzyna süýşürýär |
| At üýtgetme, `F6`, `Alt+F6`, `Shift+F6` ýa-da `Alt+A` | Köne atlary yzyna berýär |
| [Sebede](drives.md#sebet) pozmak | Faýllary Sebetden dikeldýär |
| `F7`-niň täze bukjasy | Ol henizem boş bolsa, ony aýyrýar |

Göçürme ýa-da süýşürme çalyşan faýl hemişelik ýitýär, soragda näçesiniň bolandygy aýdylýar. Hemişelik pozmagy, atributlary we baglanyşyklary yzyna alyp bolmaýar, arhiwiň içine ýa-da içinden göçürmäni ýa-da süýşürmäni hem. Amallar sanawy Navigator çykýança saklanýar we ähli faýl dolandyryjysy penjireleri tarapyndan paýlaşylýar. Buýruk setirinde tekst bolsa, `Ctrl+Z` buýruk setirine galýar.

## Faýl atributlary

`Alt+E` saýlaýyşyň atributlaryny üýtgedýär. Diňe üýtgedeniňiz ulanylýar, şonuň üçin başga tarapdan tapawutlanýan faýllar tapawutlaryny saklaýar. *Rekursiw* üýtgeşmäni bukjalaryň içindäkilere hem ulanýar.

![Faýl atributlary gutusy Tertip sahypasynda: rugsat bitleri, sekizlik tertip, ulanyjy, topar we sene](shots/file-attributes.svg)

- *Tertip* rugsatlary görkezýär: eýesi, topar we beýlekiler üçin okamak, ýazmak we işletmek tory, sekizlik san bilen birmeňzeş, eýesi we topar, sene we wagt. Torda `R`, `W` we `X` bütin hatary belleýär.
- *ACL* tertipden başga elýeterlilik dolandyryş ýazgylaryny sanawlaýar, goşýar, düzedýär we aýyrýar.
- *Xattrs* giňeldilen atributlary sanawlaýar.
- *Baýdaklar* faýl ulgamynyň baýdaklaryny görkezýär, meselem üýtgemeýän we diňe goşulýan.

`?` görkezýän gutu faýllaryň şol ýerde tapawutlanýandygyny aňladýar; her faýlyň öz görnüşinde galmagy üçin oňa degmäň.

### ACL ýazgylary

*ACL* sahypasynda *Goşmak* we *Üýtgetmek* bir ýazgyny açýar. *Görnüşi* onuň ulanyjynyň ýa-da toparyň adydygyny aýdýar, *Ady* haýsydygyny saýlaýar, *Rugsatlar* bolsa *Okamak*, *Ýazmak* we *Işlet*. *Deslapky, täze faýllar miras alýar* ony bukjanyň deslapky ýazgysy edýär: bukjanyň içinde döredilenler ony miras alýar.

### Giňeldilen atributlar

*Xattrs* sahypasynda *Goşmak* we *Üýtgetmek* bir atributy, onuň *Ady* we *Baha*-sy bilen açýar. Baha tekst, ýa-da `0x` we ondan soň on altylyk sanlar, ýa-da `0s` we ondan soň base64. Bahany goşa dyrnaga almak ony tekst edip saklaýar.

## Baglanyşyklar

`Shift+F5` saýlaýyşa ady beren bukjaňyzda baglanyşyk döredýär.

![Baglanyşyk döretmek gutusy: baglanyşyk nirä goýulýar, simwoliki ýa-da katy we Otnositel baglanyşyk parametri](shots/links.svg)

- *Simwoliki baglanyşyk* asyl nusganyň ýolyny saklaýan kiçijik faýl döredýär. Ol bukja we başga diske hem görkezip biler.
- *Katy baglanyşyk* faýla ikinji at berýär. Ol diňe faýllar üçin we diňe şol bir faýl ulgamynda işleýär.
- *Otnositel baglanyşyk* ýoly baglanyşyga görä ýazýar, şonuň üçin baglanyşygy we asyl nusgany bilelikde süýşürip bolýar. Ol diňe simwoliki baglanyşyklara degişli.

*Faýl > Baglanyşyklar* has köp zat hödürleýär: baglanyşygyň nirä görkezýänini üýtgetmek, baglanyşyklary otnositel ýa-da absolýut etmek, zaýa baglanyşyklary bellemek we katy baglanyşygy bolan faýlyň ähli atlaryny görkezmek.

### Baglanyşyklaryň nirä görkezýänini üýtgetmek

*Faýl > Baglanyşyklar > Baglanyşygyň maksadyny üýtgetmek* saýlanan simwoliki baglanyşyklary üýtgedýär.

- Bir baglanyşyk saýlanan bolsa, setirde onuň maksady üýtgetmek üçin görkezilýär. *Otnositel baglanyşyk* täze maksady baglanyşyga görä ýazýar.
- Birnäçesi saýlanan bolsa, *Gözlenýän* we *Çalyşýan* her maksadyň şol bir böleginy üýtgedýär, süýşen agaç üçin gerek bolan zat şol.

*Otnositel etmek* we *Absolýut etmek* her saýlanan baglanyşygyň maksadyny beýleki görnüşde täzeden ýazýar, şol bir faýla ýetip. *Zaýa baglanyşyklary saýlamak* paneldäki hiç ýere görkezmeýän her baglanyşygy belleýär: nyşansyz görkezilende sanawda `!` bilen bellenenler.

### Faýlyň ähli atlary

Katy baglanyşygy bolan faýlyň birnäçe ady bar, belki dürli bukjalarda. *Faýl > Baglanyşyklar > Gaty baglanyşyklary görkezmek* kursordaky faýlyň öz faýl ulgamynda bar bolan ähli atlaryny tapýar we olary panelde sanawlaýar, [Faýl gözlemek](panels.md#faýl-gözlemek) tapany sanawlaýşy ýaly; `..` üstünde `Enter` yzyna gaýdýar. Okamaga rugsat berilmedik bukjalar geçilýär, şonuň üçin faýlyň bar bolanyndan az at tapylyp biler. Jikme-jik görnüşiň *Baglanyşyklar* sütüni faýlyň näçe ady bardygyny görkezýär.

## Bölmek we birleşdirmek

*Faýl > Bölmek/birleşdirmek* kursordaky faýlda işleýär, ikisinden haýsyny edýändigini faýlyň ady kesgitleýär.

### Bölmek

Islendik adaty faýl ady beren bukjaňyzda `NAME.001`, `NAME.002` we ş.m. atly bölekler edilip bölünýär.

![Faýly bölmek gutusy: bölekler nirä goýulýar, bölegiň ölçegi we barlag jemi faýly parametri](shots/split.svg)

- *Bölek ölçegi* her bölegiň ölçegi: baýt sany, ýa-da `K`, `M` ýa-da `G` bilen gelýän san, meselem `100M` ýa-da `1.44M`.
- *Barlag jeminiň faýlyny ýazmak (.crc)* faýlyň adyny, ölçegini we barlag jemini saklaýan `NAME.crc` faýlyny hem ýazýar. Ol bilen birleşdirilen faýly barlap bolýar.

Bir bölekden uly bolmadyk faýl bölünmeýär. Total Commander, Double Commander we 7-Zip bu bölekleri birleşdirip biler.

### Birleşdirmek

Toplumyň bölegine (`NAME.001`) ýa-da `NAME.crc` faýlyna buýruk faýly ýene bitewi edip, ady beren bukjaňyzda goýýar. Ol bölekleri biri ýetmeýänçä tertip bilen okaýar. `.crc` faýly bilen netijäni hem barlaýar; barlag jemi gabat gelmese, faýl saklanýar we size aýdylýar.

## UU kodlamak we dekodlamak

UU kodlamak islendik faýly diňe tekst rugsat berilýän ýere iberip boljak ýönekeý tekste öwürýär.

### Kodlamak

`Ctrl+F7` kursordaky faýly `NAME.uue` faýlyna kodlaýar. Uly faýl bölümler bilen, her bölüm bir faýl bolup ýazylýar.

![UU kodlamak gutusy: ýazmaly faýl, prefiksler, barlag jemi derejesi, bölümdäki setirler we setir soňlary](shots/uu-encode.svg)

- *Prefiksler* maglumatdan öň setirler goşýar: faýlyň senesi we wagty, ulanylan nyşan tablisasy we statistika.
- *Barlag derejesi* dekodlananda zeper ýetenini tapyp boljak ýaly barlag jemlerini goşýar: ýok, bütin faýlyňky, her bölümiňki, her setiriňki ýa-da 64-bitlisi.
- *Bölümdäki setirler* bir bölüme näçe maglumat setiriniň girýändigi.
- *Maksat formaty* setirleriň nähili gutarýandygyny saýlaýar: DOS-daky ýaly ýa-da UNIX-däki ýaly.

### Dekodlamak

`Ctrl+F8` kursordaky faýly ady beren bukjaňyza dekodlaýar. Bir faýlda birnäçe kodlanan faýl we olaryň bölümleri islendik tertipde bolup biler.

- *Bar faýllary barlamak* eýýäm bar bolan faýly çalyşmazdan öň soraýar.
- *Ýalňyşlyk habarlaryny görkezmek* maglumatda tapylan her ýalňyşlygy görkezýär.
- *Zaýa faýllary saklamak* maglumaty zaýalanan bolsa-da faýly ýazýar.

## Barlag jemleri

Barlag jemleri sanawy her faýlyň sanly yzyny saklaýar, şeýdip faýllary soňra zaýalanmagy ýa-da üýtgemegi barada barlap bolýar.

![Barlag jemlerini hasaplamak gutusy: bäş algoritm, bir sanaw ýa-da her faýla bir sanaw we sanawyň ady](shots/checksums.svg)

*Faýl > Kodirowka > Barlag jemleri > Hasaplamak* bellenen faýllary we bellenen bukjanyň içindäkileri hasaplaýar.

- *Algoritm* *MD5*, *SHA-1*, *SHA-256*, *SHA-512* ýa-da *BLAKE2b*.
- *Ähli faýllar üçin bir sanaw* *Sanaw faýly* setirinde ady berlen bir sanaw ýazýar. *Her faýla öz sanawy* her faýlyň ýanyna sanaw ýazýar.

*Barlamak* bellenen sanawlary ýa-da kursordaky sanawy okaýar, olaryň atlandyran faýllaryny täzeden hasaplaýar we näçesiniň gabat gelendigini habar berýär. Gabat gelmedik ýa-da ýok faýllar *Meseleler* astynda sanalýar.

Sanawlar `md5sum`, `sha256sum` we olaryň garyndaşlarynyň ýazýan we barlaýan sanawlarydyr, şonuň üçin her tarap beýlekisiniňkini barlap biler. Sanawyň algoritmi onuň ady boýunça, meselem `.sha256sum`, `.sha256` ýa-da `SHA256SUMS`, ýa-da beýle bolmasa jemleriniň uzynlygy boýunça anyklanýar.

## Şifrlemek

*Faýl > Kodirowka > Şifrlemek* faýllary GnuPG (`gpg`) ýa-da `age` bilen şifrleýär we şifrini açýar. Gurnalmadyk programma çalaryp görkezilýär.

![Faýllary şifrlemek gutusy: programma, parol sözlemi ýa-da alyjylaryň açarlary we iki parametr](shots/encryption.svg)

*Şifrlemek* bellenen faýllarda we bellenen bukjanyň içindäkilerde işleýär. Her faýl öz ýanynda `NAME.gpg` ýa-da `NAME.age` bolup ýazylýar.

- *Programma* *GnuPG (gpg)* ýa-da *age*.
- *Şifrlemek usuly*: ikiýaly ýazylýan *Parol sözlemi* ýa-da *Alyjylaryň açarlary*. Alyjylar boşluklar bilen bölünýär: gpg üçin açar ID-leri ýa-da barmak yzlary, age üçin açarlar ýa-da açar faýllary. *Açarlar...* gpg-niň açarlaryndan saýlaýar.
- *ASCII tekst* şifrlenen faýllary tekst edip ýazýar; gpg olary `NAME.asc` diýip atlandyrýar.
- *Asyl nusgalary pozmak* şifrlenen nusga ýazylandan soň her faýly aýyrýar.

*Şifri açmak* bellenen şifrlenen faýllarda ýa-da kursordaky faýlda işleýär we her birini giňeltmesiz adyň astynda ýanyna ýazýar. Parol sözlemi diňe faýl talap edende we hemmesi üçin bir gezek soralýar.

## Teksti öwürmek

*Faýl > Kodirowka > Teksti öwürmek* bellenen tekst faýllaryny ýa-da kursordaky faýly başga kodirowkada ýa-da başga setir soňlary bilen täzeden ýazýar. Her faýl ýerinde üýtgedilýär.

![Tekst faýllaryny öwürmek gutusy: ýazmaly kodirowka, beýleki faýllary nädip okamaly we setir soňlary](shots/convert-text.svg)

- *Kodirowka* faýllaryň ýazylýan kodirowkasy.
- *UTF-8 dälleri okamak* UTF-8 bolmadyk we baýt tertibi belgisi ýok faýl üçin çaklanylýan kodirowka. Hiç biri saýlanmasa, beýle faýla degilmeýär.
- *Setir soňlary*: *Her setiriňkini goýmak*, *LF (Unix)*, *CRLF (DOS, Windows)* ýa-da *CR (köne Mac)*.
- *Faýllaryň wagtyny saklamak* her täzeden ýazylan faýla öňki wagtyny berýär.

Ikilik ýaly görünýän faýla, teksti saýlanan kodirowkada ýazylyp bilinmeýän faýla we örän uly faýla degilmeýär, sebäbi size aýdylýar. Üýtgemän galjak faýl ýazylmaýar.

## Bilen aç

*Faýl > Bilen aç* kursordaky faýly iş stolunyň programmalarynyň birinde açýar, ony dolandyrýan programmalaryň sanawyndan saýlanýar, adaty biri ilkinji.

- *Başga programmalar* gurnalan beýleki ähli programmalary sanawlaýar.
- *Deslapky etmek* görnüşiň şu wagtdan bäri haýsy programma bilen açylýandygyny saýlaýar we hiç zat açmaýar.
- *Buýruk...* öz buýruk setiriňizi soraýar. Onuň içindäki `!.!` faýly aňladýar; ol bolmasa faýlyň ady ahyryna goýulýar. Buýruk konsolda işleýär, her giňeltme ulanylan buýruklaryň taryhyny saklaýar.

Ol iş stolunyň `gio` ýa-da KDE gurallaryny talap edýär; sazlamalaryň [Aragatnaşyk](settings.md#aragatnaşyk) sahypasynda *Iş stoly* diýen ýere serediň. Serwerdäki faýl ilki getirilýär. Programmanyň üýtgedeni yzyna iberilmeýär; *Buýruk...* üýtgedeni bolsa buýruk gutaransoň iberilýär.

`extensions.ini`-däki hiç bir ýazgynyň almaýan faýlynda `Enter` ony iş stolunyň programmasynda hem açýar, [Faýl panelleri](settings.md#faýl-panelleri) sahypasynda *Beýlekileri iş stoluna* bellenen bolsa.

## Çap etmek

`Ctrl+F9` ýa-da *Faýl > Çap etmek* saýlanan faýllary soradanyndan soň çap edýär. Olar ulgamyň printerine `lp` arkaly, ol ýok ýerde `lpr` arkaly gidýär, olar `$PRINTER` printerinde ýa-da deslapky printerde çap edýär. Bukjalar geçilýär, we her faýl printere gidenden soň belgisi aýrylýar. Redaktor tekstini `F8` bilen çap edýär.
