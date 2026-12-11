# Spraudņi

Spraudnis ir kods, ko uzrakstījis kāds cits, nevis Navigator autori, un ko Navigator ielādē, kad tiek palaists.
Spraudnis var pievienot komandas, izvēlnes ierakstus, logus, uzstādījumus, paneļa kolonnas, savienojumus un arhīvu
formātus vai atteikt kādu darbību (piemēram, spraudnis var neļaut izdzēst noteiktus failus). Spraudņi nav DOS
Navigator daļa — tam to nebija.

**Spraudnis strādā ar jūsu tiesībām**: tas var lasīt un mainīt visu, ko varat jūs. Instalējiet spraudņus no
kataloga, kura spraudņus kāds ir izlasījis, vai no cilvēkiem, kuriem uzticaties.

Katra izmaiņa spraudņos stājas spēkā, kad Navigator nākamreiz tiek palaists. Navigator nekad neielādē un neizlādē
spraudni, kamēr darbojas.

## Kur spraudņi papildina izvēlnes

Spraudņi nepagarina Navigator izvēlnes. Spēle ir `≡ > Spēles`, kas ieņem *Spēles* vietu, tiklīdz ir instalēts kāds
spēles spraudnis, un pirmā ir paša Navigator spēle. Tas, ko spraudnis pievieno citai izvēlnei, ir šīs izvēlnes
apakšizvēlnē *Spraudņi* (`Rīki > Spraudņi`, `Disks > Spraudņi`), tāpat kā tas, ko tas pievieno labā klikšķa izvēlnei,
ir šīs izvēlnes apakšizvēlnē *Spraudņi*. Katra parādās tikai tad, kad kāds spraudnis tajā kaut ko ielicis.

Funkcija, kas bija Navigator daļa, pirms tā kļuva par vienu no [paša Navigator spraudņiem](#paša-navigator-spraudņi), saglabā savu veco
vietu: *Fails > Projekti*, *Fails > Kodējums > Kriptogrāfija*, *Redaktors > Iestatījumi > Dalīts priekšskatījums*, *Redaktors > Valodas serveris*, *Disks > Direktoriju izmēri* un *Rīki > Savienojumi*
un *Rīki > Attālā čaula* ieraksti.

## Paša Navigator spraudņi

Arī šos spraudņus raksta Navigator autori, taču tie nav Navigator pakotņu daļa: instalējiet kādu no
[kataloga](#katalogs) vai ar `nav plugin install ID`. Pēc instalēšanas tā rokasgrāmata ir redzama sadaļā *Spraudņi*
palīdzības satura beigās.

| Spraudnis | Ko tas pievieno |
|---|---|
| `ftp`, `smb`, `s3`, `rclone` | FTP un FTPS serverus, Windows un Samba koplietojumus, Amazon S3 un saderīgas krātuves un katru rclone attālo krātuvi |
| `containers`, `k8s` | Docker un Podman konteinerus, Android ierīces caur adb, Kubernetes podus |
| `documents` | reStructuredText, PDF, EPUB, Word, OpenDocument un citus, ko `F3` rāda kā lapu |
| `encryption` | *Fails > Kodējums > Kriptogrāfija*, ar GnuPG vai age |
| `dirsizes` | *Disks > Direktoriju izmēri*: kas aizņem vietu direktorijā |
| `preview` | *Redaktors > Iestatījumi > Dalīts priekšskatījums*: Rādīt Markdown vai HTML tekstu atveidotu blakus pašam |
| `lsp` | *Redaktors > Valodas serveris*: Atvērt tekstu valodas serverī, ko tam nosaka lsp.ini |
| `api` | *Rīki > Spraudņi > API klients*: HTTP pieprasījumi, nosūtīti un glabāti tāpat kā Bruno, ar vidēm un vēsturi; Postman, OpenAPI un cURL imports |
| `irc` | *Rīki > Spraudņi > IRC klients*: IRC tāpat, kā to runā mIRC, cilne katram kanālam un privātai sarunai, ar žurnāliem un DCC failu pārsūtīšanu |
| `projects` | *Fails > Projekti*: mapes koks blakus redaktoram, tās faili cilnēs |
| `processes`, `services` | Procesu sarakstu un sistēmas monitoru; sistēmas servisus |
| `git`, `vcs` | git žurnālu, komitus un zarus; statusa burtus git, Mercurial, Subversion un Jujutsu |

Pārējos uzskaita katalogs: rezerves kopijas, momentuzņēmumi, seifi, birkas, fotoattēli, mūzika, PDF rīki, mūzikas
atskaņotājs, cron darbi, tīmekļa koplietošana, asistents un spēles.

## Logs Spraudņi

`Iestatījumi > Spraudņi` uzskaita katru spraudni ar tā versiju un stāvokli:

| Stāvoklis | Ko tas nozīmē |
|---|---|
| Strādā | Ielādēts un darbojas |
| Izslēgta | Atspējots; Navigator to neielādē |
| Neizdevās | Ielādējot vai palaižot tas izraisīja kļūdu un tika izlaists. Rindas zem saraksta vispirms pasaka, kāpēc; [`Kāpēc`](#kad-spraudnis-neizdodas) parāda visu atskaiti |
| Nav šim Navigator | Tas uzrakstīts citai Navigator vai tā spraudņu saskarnes versijai un netiek ielādēts |
| Ieslēgts pēc pārstarta, Izslēgts pēc pārstarta, Noņemts pēc pārstarta, *versija* pēc pārstarta | Izmaiņa, kas gaida, kad Navigator tiks palaists atkal |

Rindas zem saraksta ir par spraudni zem kursora: kāpēc tas neizdevās vai ir izlaists, ja tā ir, tad tā apraksts,
kategorija un birkas, tad no kurienes tas nāk: instalējis Navigator, instalēts ar pip vai direktorija `plugins/`
blakus `navigator.ini`.

| Poga | Ko tā dara |
|---|---|
| Iespējot, Atspējot | Ieslēdz vai izslēdz spraudni no nākamās palaišanas. Tas tiek ierakstīts `navigator.ini`, sadaļā `[plugins]` |
| Noņemt | Noņem spraudni, ko instalējis Navigator, un jautā, vai noņemt arī tā uzstādījumus, tā tabulas datubāzē un tā failus. Ar pip instalētu spraudni noņem ar pip; spraudni `plugins/` — izdzēšot tā direktoriju |
| Instalēt | Instalē spraudni no faila vai adreses (skatiet zemāk) |
| Katalogs | Atver [katalogu](#katalogs) |
| Uzstādīt | Atver spraudņa lapu `Iestatījumi > Uzstādījumi`, ja strādājošam spraudnim tāda ir |
| Kāpēc | Spraudnim, kas neizdevās vai ir izlaists: [kāpēc](#kad-spraudnis-neizdodas), pilnībā |
| Pārstartēt | Palaiž Navigator no jauna, paturot logus uz darbvirsmas, lai izmaiņas stātos spēkā. Par nesaglabātiem tekstiem un darbu fonā tas jautā tāpat kā izejot |
| Aizvērt | Aizver logu. Tas, ko izdarīja pogas, paliek |

## Kad spraudnis neizdodas

`Kāpēc` atver logu ar iemeslu, kāpēc spraudnis neizdevās, un zem tā atskaiti, ko Navigator ierakstīja `errors.log`
(blakus savai datubāzei), kad spraudnis izraisīja kļūdu, to importējot, reģistrējot vai palaižot: kļūdu un koda
rindas, no kurām tā nāca, pēdējā rinda — pati kļūda. `Kopēt` ieliek iemeslu un atskaiti starpliktuvē, lai tos varētu
nosūtīt spraudņa uzturētājam. Spraudnim, kas izlaists, pirms vispār palaists kāds tā kods (tā `plugin.toml` nevarēja
nolasīt vai tas ir citam Navigator), atskaites nav: iemesls ir viss, kas ir.

Bieži iemesli:

| Iemesls | Ko darīt |
|---|---|
| `loading: ModuleNotFoundError: No module named ...` | Spraudnim vajag bibliotēku, kas nav instalēta. Instalējiet to vēlreiz no kataloga, kas instalē visu vajadzīgo, vai instalējiet bibliotēku |
| `... is not an installed package` | Ieejas punkts nosauc pakotni, ko Python nevar atrast: ar pip noņemts, bet ne līdz galam noņemts spraudnis. Instalējiet to vēlreiz vai noņemiet ar pip |
| `... has the id` | Diviem spraudņiem ir viens un tas pats ID; tiek ielādēts pirmais atrastais, otrs izlaists |

## Katalogs

`Katalogs` nolasa spraudņu indeksu — Navigator uzturētāju izlasīto spraudņu sarakstu — un rāda tos režģī, tik lielā,
cik ļauj ekrāns. Rakstiet laukā `Meklēt` (vai vienkārši rakstiet režģī), lai paliktu spraudņi, kuru nosaukumā,
aprakstā vai birkās ir katrs ierakstītais vārds. `Kategorija` atstāj vienas šķiras spraudņus: faili un diski,
skatītāji un dokumenti, izstrāde, sistēma, multivide, produktivitāte, MI, spēles vai visi. Katra rinda rāda:

| Kolonna | Ko tā rāda |
|---|---|
| Statuss | *Instalēts*, *Atjauninājums* (iznācis jaunāks laidiens nekā jums), *Nav pieejams* (neviens laidiens neder šim Navigator, Python vai datoram) vai neko: nav instalēts |
| Spraudnis, Vārds | Spraudņa ID un nosaukums |
| Kategorija | Kādas šķiras spraudnis tas ir (pietiekami platā ekrānā; citādi tas parādās zem režģa) |
| Jaunākā | Tā jaunākais laidiens, kas der šim Navigator, Python un datoram |
| Instalēts | Jūsu versija, ja tāda ir |
| Apraksts | Ko tas dara (pietiekami platā ekrānā; citādi tas parādās zem režģa) |

Instalētie spraudņi tiek zīmēti saraksta izcēluma krāsā, atjauninājumi treknrakstā, bet nepieejamie bāli. Noklikšķiniet
uz kolonnas virsraksta, lai kārtotu pēc tās, un vēlreiz, lai apgrieztu secību. Rinda virs režģa saskaita uzskaitītos
spraudņus, cik no tiem ir instalēti un cik ir atjauninājums. Zem režģa ir spraudņa zem kursora apraksts, tā kategorija
un birkas un tas, kas no tā ir instalēts.

Poga blakus pasaka, ko tā darīs: `Instalēt` instalē jaunāko piemēroto laidienu, `Atjaunināt` aizstāj ar to jūsu
versiju, un uz tās rakstīts `Instalēts` (un tā neko nedara), kad jums ir jaunākā. Dubultklikšķis uz rindas vai Enter
uz tās dara to pašu. Katalogs paliek atvērts, un tā rinda kļūst *Instalēts*, lai jūs varētu pāriet pie nākamā
spraudņa. `Atjaunināt visus` augšā atjaunina katru spraudni, kam ir atjauninājums, vienu pēc otra zem progresa joslas;
`Atcelt` apstājas, tiklīdz pašlaik instalējamais spraudnis ir gatavs, un spraudnis, kas neizdodas, tiek nosaukts
beigās, kamēr pārējie tomēr tiek atjaunināti. Instalētais darbojas no nākamās Navigator palaišanas: aizverot katalogu,
atgriežas logā Spraudņi, kur to izdara `Pārstartēt`.

Katrs spraudnis un katra tam vajadzīgā bibliotēka tiek lejupielādēta un pārbaudīta pret indeksā doto kontrolsummu;
fails, kas atšķiras, tiek noraidīts. Indekss ir parakstīts, un Navigator pārbauda parakstu, ja ir instalēts `gpg`. Kad
rinda kataloga apakšā saka, ka indekss nav verificēts, Navigator to nevarēja pārbaudīt un paļaujas uz drošo
savienojumu un kontrolsummām.

## Instalēšana no faila

`Instalēt` prasa spraudņa wheel (`.whl` failu), tā pakotnes `.zip` vai kāda no tiem `https://` adresi. Tā instalētu
spraudni neviens nav pārskatījis, tāpēc Navigator pirms instalēšanas pajautā.

## No komandrindas

Komanda `nav plugin` dara to pašu, neatverot Navigator:

```
nav plugin list                    katrs spraudnis un tā stāvoklis
nav plugin search WORDS            kataloga spraudņi ar šiem vārdiem (--category ID: vienas šķiras)
nav plugin install NAME            spraudnis no kataloga (NAME==VERSION vienam laidienam)
nav plugin install FILE.whl        spraudnis no faila vai https:// adreses, pēc jautājuma
nav plugin update                  jaunāki laidieni tam, ko instalēja katalogs
nav plugin disable NAME            un enable
nav plugin remove NAME             --purge noņem arī tā uzstādījumus, tabulas un failus
nav plugin info NAME               ko spraudnis saka par sevi un kur tas atrodas
```

`nav --no-plugins` palaiž Navigator bez neviena spraudņa, un tas palīdz, kad kāds spraudnis neļauj Navigator
darboties.

## Kur glabājas spraudņi

Navigator glabā savus instalētos spraudņus `~/.local/share/navigator/plugins/` (zem `$XDG_DATA_HOME`, ja tas ir
iestatīts), bet spraudņa paša failus `~/.local/share/navigator/plugin-data/`. Navigator neielādē nevienu spraudni no
direktorijas, ko var mainīt cits lietotājs. Spraudņa palīdzības lapas ir uzskaitītas šīs palīdzības satura lapā,
sadaļā *Spraudņi*.
