# Plaginler

Plagin — Navigator-yň awtorlaryndan başga biriniň ýazan kody, ony Navigator işe başlanda ýükleýär. Plagin buýruklary,
menýu elementlerini, penjireleri, sazlamalary, panel sütünlerini, baglanyşyklary we arhiw formatlaryny goşup bilýär
ýa-da bir amaly ýerine ýetirmekden ýüz öwrüp bilýär (meselem, plagin käbir faýllaryň pozulmagyna ýol bermän biler).
Plaginler DOS Navigator-yň bölegi däl, onda hiç hili plagin ýokdy.

**Plagin siziň hukuklaryňyz bilen işleýär**: siziň okap we üýtgedip bilýän zadyňyzyň hemmesini ol hem okap we üýtgedip
bilýär. Plaginleri plaginlerini kimdir biri okap çykan katalogdan ýa-da ynanýan adamlaryňyzdan guruň.

Plaginlerdäki her bir üýtgeşme Navigator indiki gezek işe başlanda güýje girýär. Navigator işläp durka hiç haçan
plagini ýüklemeýär hem, düşürmeýär hem.

## Plaginler menýulara nirä goşýar

Plaginler Navigator-yň menýularyny uzaltmaýar. Oýun `≡ > Oýunlar` içinde bolýar, ol oýun plagini gurnalandan soň
*Oýun* elementiniň ornuny tutýar, Navigator-yň öz oýny bolsa birinji durýar. Plaginiň başga menýa goşýan zady şol
menýunyň *Plaginler* içki menýusynda bolýar (`Gurallar > Plaginler`, `Disk > Plaginler`), edil şonuň ýaly, onuň sag
düwme bilen basylanda çykýan menýa goşýan zady hem şol menýunyň *Plaginler* içki menýusynda bolýar. Olaryň her biri
diňe käbir plagin oňa bir zat goýanda görünýär.

[Navigator-yň öz plaginleriniň](#navigator-yň-öz-plaginleri) birine öwrülmezden öň Navigator-yň bölegi bolan mümkinçilik
öňki ýerinde galýar: *Faýl > Taslamalar*, *Faýl > Kodirowka > Şifrlemek*, *Redaktor > Parametrler > Deslapky görnüş ýanynda*, *Redaktor > Dil serweri*, *Disk > Bukjalaryň ölçegleri*, şeýle hem
*Gurallar > Baglanyşyk* we *Gurallar > Uzak gabyk* elementleri.

## Navigator-yň öz plaginleri

Bu plaginleri hem Navigator-yň awtorlary ýazýar, emma olar Navigator-yň paketleriniň bölegi däl: birini
[katalogdan](#katalog) ýa-da `nav plugin install ID` bilen guruň. Gurnalandan soň onuň gollanmasy Kömegiň
mazmunynyň ahyrynda *Plaginler* aşagynda sanalýar.

| Plagin | Näme goşýar |
|---|---|
| `ftp`, `smb`, `s3`, `rclone` | FTP we FTPS serwerleri, Windows we Samba umumy bukjalary, Amazon S3 we oňa gabat gelýän ammarlar, rclone-yň bilýän her bir uzak ýeri |
| `containers`, `k8s` | Docker we Podman konteýnerleri, adb arkaly Android enjamlary, Kubernetes pod-lary |
| `documents` | `F3`-iň sahypa hökmünde görkezýän reStructuredText, PDF, EPUB, Word, OpenDocument we beýleki faýllary |
| `encryption` | *Faýl > Kodirowka > Şifrlemek*, GnuPG ýa-da age bilen |
| `dirsizes` | *Disk > Bukjalaryň ölçegleri*: bukjanyň içinde ýeri näme tutýar |
| `preview` | *Redaktor > Parametrler > Deslapky görnüş ýanynda*: Markdown ýa-da HTML tekstini işlenen görnüşde ýanynda görkezmek |
| `lsp` | *Redaktor > Dil serweri*: Teksti lsp.ini-niň onuň üçin görkezýän dil serwerinde açmak |
| `api` | *Gurallar > Plaginler > API müşderisi*: Bruno ýaly iberilýän we saklanýan HTTP soraglary, gurşawlar we taryh bilen; Postman, OpenAPI we cURL importy |
| `irc` | *Gurallar > Plaginler > IRC müşderi*: mIRC ýaly IRC, her kanal we şahsy söhbet üçin bir bölüm, žurnallar we DCC faýl geçirişleri bilen |
| `projects` | *Faýl > Taslamalar*: redaktoryň ýanynda bukjanyň agajy, onuň faýllary goýmalarda |
| `processes`, `services` | Prosesleriň sanawy we ulgam monitory; ulgamyň hyzmatlary |
| `git`, `vcs` | git-iň žurnaly, commit-leri we şahalary; git, Mercurial, Subversion we Jujutsu üçin ýagdaý harplary |

Galanlaryny katalog sanaýar: ätiýaçlyk nusgalary, snapshot-lar, seýfler, bellikler, suratlar, aýdym-saz, PDF gurallary,
aýdym-saz oýnadyjy, cron işleri, web arkaly paýlaşmak, kömekçi we oýunlar.

## Plaginler penjiresi

`Parametrler > Plaginler` her bir plagini wersiýasy we ýagdaýy bilen sanaýar:

| Ýagdaý | Manysy |
|---|---|
| Işleýär | Ýüklenen we işleýär |
| Öçük | Öçürilen; Navigator ony ýüklemeýär |
| Başa barmady | Ýüklenende ýa-da işe başlanda ýalňyşlyk berdi we bir gyrada goýuldy. Sanawyň aşagyndaky setirler ilki sebäbini aýdýar; [`Näme üçin`](#plagin-başa-barmasa) doly hasabaty görkezýär |
| Bu Navigator üçin däl | Navigator-yň ýa-da onuň plagin interfeýsiniň başga wersiýasy üçin ýazylan, şonuň üçin ýüklenmeýär |
| Täzeden açylanda açyk, Täzeden açylanda öçük, Täzeden açylanda ýok, Täzeden açylanda *wersiýa* | Navigator-yň täzeden işe başlamagyna garaşýan üýtgeşme |

Sanawyň aşagyndaky setirler kursordaky plagin barada: eger ol başa barmadyk ýa-da bir gyrada goýlan bolsa, näme
üçindigi, soňra onuň beýany, kategoriýasy we bellikleri, soňra nireden gelendigi: Navigator gurnapdyr, pip bilen
gurnalypdyr ýa-da `navigator.ini`-niň ýanyndaky `plugins/` içindäki bukja.

| Düwme | Näme edýär |
|---|---|
| Açmak, Öçürmek | Plagini indiki işe başlamakdan açýar ýa-da öçürýär. Bu `navigator.ini`-de, `[plugins]` aşagynda ýazylýar |
| Aýyrmak | Navigator-yň gurnan plaginini aýyrýar we onuň sazlamalaryny, maglumatlar bazasyndaky tablisalaryny we faýllaryny hem aýyrmalymy diýip soraýar. pip bilen gurnalan plagin pip bilen aýrylýar; `plugins/` içindäkisi bukjasyny pozmak bilen |
| Gurnamak | Plagini faýldan ýa-da salgydan gurnaýar (aşakda serediň) |
| Katalog | [Katalogy](#katalog) açýar |
| Sazlamalar | Sahypasy bolan işleýän plagin üçin onuň `Parametrler > Sazlamalar` içindäki sahypasyny açýar |
| Näme üçin | Başa barmadyk ýa-da bir gyrada goýlan plagin üçin: [sebäbini](#plagin-başa-barmasa) doly |
| Täzeden aç | Üýtgeşmeler güýje girer ýaly, Navigator-y iş stolundaky penjireleri saklap täzeden işe girizýär. Çykyşdaky ýaly ýatda saklanmadyk tekstler we fondaky işler barada soraýar |
| Ýapmak | Penjiräni ýapýar. Düwmeleriň edenleri saklanýar |

## Plagin başa barmasa

`Näme üçin` plaginiň başa barmazlygynyň sebäbi bolan penjiräni açýar, onuň aşagynda bolsa plagin import edilende, hasaba
alnanda ýa-da işe başlanda ýalňyşlyk berende Navigator-yň `errors.log`-a (öz maglumatlar bazasynyň ýanyna) ýazan
hasabaty durýar: ýalňyşlyk we onuň gelen kod setirleri, iň soňky setiri ýalňyşlygyň özi. `Göçürmek` sebäbi we hasabaty
alyş-çalyş buferine goýýar, olary plagini goldaýan adama ibermek üçin. Hiç bir kody işlemänkä bir gyrada goýlan plaginiň
(onuň `plugin.toml` faýlyny okap bolmady ýa-da ol başga Navigator üçin) hasabaty ýok: bar zat sebäbi.

Köp duş gelýän sebäpler:

| Sebäp | Näme etmeli |
|---|---|
| `loading: ModuleNotFoundError: No module named ...` | Plagine gurnalmadyk kitaphana gerek. Ony katalogdan täzeden guruň, ol gerek zatlarynyň hemmesini gurnaýar, ýa-da kitaphanany guruň |
| `... is not an installed package` | Giriş nokady Python-yň tapyp bilmeýän paketini atlandyrýar: pip bilen aýrylan, ýöne doly aýrylmadyk plagin. Ony täzeden guruň ýa-da pip bilen aýryň |
| `... has the id` | Iki plaginiň identifikatory birmeňzeş; ilki tapylany ýüklenýär, beýlekisi bir gyrada goýulýar |

## Katalog

`Katalog` plagin indeksini, ýagny Navigator-y goldaýanlaryň okap çykan plaginleriniň sanawyny okaýar we olary ekranyň
mümkinçilik berşi ýaly uly gözenekde görkezýär. `Gözlemek` meýdançasyna ýazyň (ýa-da göni gözenekde ýazyň), şonda
diňe adynda, beýanynda ýa-da belliklerinde ýazylan her bir söz bolan plaginler galýar. `Kategoriýa` bir görnüşdäkileri
galdyrýar: faýllar we diskler, görkezijiler we resminamalar, işläp düzmek, ulgam, multimedia, öndürijilik, EA, oýunlar
ýa-da hemmesi. Her setir görkezýär:

| Sütün | Näme görkezýär |
|---|---|
| Ýagdaý | *Gurnaldy*, *Täzele* (siziňkiden täze neşir çykdy), *Elýeterli däl* (bu Navigator-a, Python-a ýa-da kompýutere gabat gelýän neşir ýok) ýa-da hiç zat: gurnalmadyk |
| Goşmaça, Ady | Plaginiň identifikatory we ady |
| Kategoriýa | Plaginiň görnüşi (ýeterlik giň ekranda; bolmasa gözenegiň aşagynda görkezilýär) |
| Iň täzesi | Onuň bu Navigator-a, Python-a we kompýutere gabat gelýän iň täze neşiri |
| Gurnaldy | Sizdäki wersiýa, bar bolsa |
| Beýany | Näme edýändigi (ýeterlik giň ekranda; bolmasa gözenegiň aşagynda görkezilýär) |

Gurnalan plaginler sanawyň bellik reňkinde, täzelenmeler galyň şriftde, elýeterli däller bolsa öçügsi çekilýär.
Sütüniň adyna basyň — şol boýunça tertiplenýär, ýene basyň — tertip tersine bolýar. Gözenegiň üstündäki setir sanawdaky
plaginleri, olaryň näçesiniň gurnalandygyny we näçesiniň täzelenmesiniň bardygyny sanaýar. Gözenegiň aşagynda
kursordaky plaginiň beýany, kategoriýasy we bellikleri hem-de ondan näme gurnalandygy durýar.

Onuň ýanyndaky düwme näme etjekdigini aýdýar: `Gurnamak` iň täze laýyk neşiri gurnaýar, `Täzele` siziň wersiýaňyzy oňa
çalyşýar, sizde iň täzesi bar bolsa, onda `Gurnaldy` diýip ýazylýar (we hiç zat etmeýär). Setire iki gezek basmak
ýa-da onda `Enter` hem şony edýär. Katalog açyk galýar, setiri *Gurnaldy* bolýar, şonuň üçin indiki plagine geçip
bilersiňiz. Ýokardaky `Ählisini täzele` täzelenmesi bolan her bir plagini progres zolagynyň aşagynda biri-biriniň
yzyndan täzeleýär; `Bes et` gurnalýan plagin tamamlanandan soň durýar, başa barmadyk plagin bolsa ahyrynda aýdylýar,
galanlary welin täzelenmegini dowam edýär. Gurnalan zat Navigator-yň indiki işe başlamagyndan işleýär: katalogy ýapsaňyz,
Plaginler penjiresine dolanýarsyňyz, ol ýerde muny `Täzeden aç` edýär.

Her bir plagin we oňa gerek her bir kitaphana ýüklenip alynýar we indeksiň berýän barlag jemi bilen barlanýar; tapawutly
faýl kabul edilmeýär. Indeks gol çekilen, `gpg` gurnalan bolsa, Navigator goly barlaýar. Katalogyň aşaky setiri indeksiň
tassyklanmandygyny aýdýan bolsa, Navigator ony barlap bilmändir we howpsuz baglanyşyga hem-de barlag jemlerine daýanýar.

## Faýldan gurnamak

`Gurnamak` plaginiň wheel faýlyny (`.whl` faýly), onuň paketiniň `.zip` faýlyny ýa-da olaryň biriniň `https://` salgysyny
soraýar. Şeýle gurnalan plagini hiç kim barlamandyr, şonuň üçin Navigator ony gurnamazdan öň soraýar.

## Buýruk setirinden

`nav plugin` buýrugy Navigator-y açman şol zady edýär:

```
nav plugin list                    her bir plagin we onuň ýagdaýy
nav plugin search WORDS            şol sözler bolan katalog plaginleri (--category ID: bir görnüşdäkiler)
nav plugin install NAME            katalogdan plagin (bir neşir üçin NAME==VERSION)
nav plugin install FILE.whl        faýldan ýa-da https:// salgydan plagin, soraýandan soň
nav plugin update                  katalogyň gurnanlarynyň täze neşirleri
nav plugin disable NAME            we enable
nav plugin remove NAME             --purge onuň sazlamalaryny, tablisalaryny we faýllaryny hem aýyrýar
nav plugin info NAME               plagin özi barada näme aýdýar we nirede ýerleşýär
```

`nav --no-plugins` Navigator-y hiç bir plaginsiz işe girizýär, bu plagin Navigator-yň işlemegine päsgel berende kömek
edýär.

## Plaginler nirede saklanýar

Navigator özüniň gurnan plaginlerini `~/.local/share/navigator/plugins/` içinde (`$XDG_DATA_HOME` bellenen bolsa, onuň
aşagynda), plaginiň öz faýllaryny bolsa `~/.local/share/navigator/plugin-data/` içinde saklaýar. Navigator başga
ulanyjynyň üýtgedip bilýän bukjasyndan hiç bir plagini ýüklemeýär. Plaginiň kömek sahypalary bu kömegiň mazmun
sahypasynda, *Plaginler* aşagynda sanalýar.
