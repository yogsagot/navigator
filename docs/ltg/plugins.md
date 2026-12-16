# Spraudni

Spraudnis ir kods, kū uzraksteja kaids cyts, na Navigator autori, i kū Navigator īlod, kod suocās. Spraudnis var
dalikt komandys, izvieļnis īrokstus, lūgus, īstatejumus, paneļu kolonys, savīnuojumus i arhivu formatus, voi atsaceit
kaidu darbeibu (spraudnis, pīmāram, var nalaist dzēst nazcik failu). Spraudni nav DOS Navigator daļa, jam jūs nabeja.

**Spraudnis struodoj ar jiusu tīseibom**: tys var laseit i maineit vysu, kū var jius. Instalejit spraudņus nu kataloga,
kura spraudņus kaids ir izlasejs, voi nu ļaužu, kurim jius uztycat.

Kotra spraudņu maiņa suoc struoduot, kod Navigator nuokūšū reizi suocās. Navigator nikod naīlod i naizlod spraudņa,
kamār struodoj.

## Kur spraudni pīlik izvieļnem

Spraudni napagarynoj Navigator izvieļņu. Spēle ir `≡ > Spēlis`, kas īnam *Spēle* vītu, tiklai kai ir instalāts
spēlis spraudnis, i Navigator poša spēle ir pyrmuo. Tys, kū spraudnis pīlik cytai izvieļnei, ir tuos izvieļnis
apakšizvieļnē *Spraudni* (`Reiki > Spraudni`, `Disks > Spraudni`), taipat kai tys, kū jis pīlik lobuos pūgys
izvieļnei, ir tuos izvieļnis apakšizvieļnē *Spraudni*. Kotra ruodās viņ tod, kod kaids spraudnis tymā kū ir īlics.

Funkceja, kas beja Navigator daļa, īprīkš tuo kai tuo palyka par vīnu nu [Navigator pošys spraudņu](#navigator-pošys-spraudni),
patur sovu vacū vītu: *Fails > Projekti*, *Fails > Kodiešona > Kriptografeja*, *Redaktors > Īstatejumi > Dalāts prīkšskots*, *Redaktors > Volūdys serveris*, *Disks > Direktoreju lelumi* i
*Reiki > Savīnuojumi* i *Reiki > Attuoluo čaula* īroksti.

## Navigator pošys spraudni

Navigator autori roksta ari itūs spraudņus, bet jī nav Navigator pakotņu daļa: instalejit jūs nu
[kataloga](#katalogs) voi ar `nav plugin install ID`. Kod spraudnis ir instalāts, juo rūkysgruomota ir saroksteita zam
*Spraudni* Paleiga satura beiguos.

| Spraudnis | Kū tys pīlik |
|---|---|
| `ftp`, `smb`, `s3`, `rclone` | FTP i FTPS serverus, Windows i Samba kūplītuojumus, Amazon S3 i sadereigu glabuotivi, i vysus rclone attuolūs resursus |
| `containers`, `k8s` | Docker i Podman konteinerus, Android īreices caur adb, Kubernetes podus |
| `documents` | reStructuredText, PDF, EPUB, Word, OpenDocument i cytus, kurus `F3` ruoda kai lopu |
| `encryption` | *Fails > Kodiešona > Kriptografeja*, ar GnuPG voi age |
| `dirsizes` | *Disks > Direktoreju lelumi*: kas aizjam vītu direktorejā |
| `preview` | *Redaktors > Īstatejumi > Dalāts prīkšskots*: Ruodeit Markdown voi HTML tekstu atveiduotu blokus sev |
| `lsp` | *Redaktors > Volūdys serveris*: Attaiseit tekstu volūdys serverī, kuru jam nūsoka lsp.ini |
| `api` | *Reiki > Spraudni > API klients*: HTTP pīprasejumi, nūsyuteiti i globuoti taipat kai Bruno, ar vidim i viesturi; Postman, OpenAPI i cURL imports |
| `irc` | *Reiki > Spraudni > IRC klients*: IRC taipat, kai jū runoj mIRC, šķierkle kotram kanalam i privatai sarunai, ar žurnalim i DCC failu puorsyuteišonu |
| `projects` | *Fails > Projekti*: direktorejis kūks blokus redaktoram, juos faili šķierkļūs |
| `processes`, `services` | Procesu saroksts i sistemys monitors; sistemys pakolpuojumi |
| `git`, `vcs` | git žurnals, komiti i zori; statusa burti git, Mercurial, Subversion i Jujutsu |

Katalogs saroksta puorejūs: rezervis kopejis, momentuzjāmumus, seifus, birkys, fotografejis, muzyku, PDF reikus,
muzykys atskaņuotuoju, cron dorbus, kūplītuošonu caur tymeklī, paleigu i spēlis.

## Spraudņu lūgs

`Īstatejumi > Spraudni` saroksta vysus spraudņus ar jūs verseju i stuovūkli:

| Stuovūklis | Kū tys nūzeimoj |
|---|---|
| Struodoj | Īluodāts i struodoj |
| Izslāgta | Atslāgts; Navigator juo naīlod |
| Naizadeve | Īluodejūt voi suocūt tys izmete kļaudu i tyka izlaists. Rindys zam saroksta vyspyrms pasoka, kāpēc; [`Kāpēc`](#kod-spraudnis-naizadūd) ruoda vysu zinuojumu |
| Na itam Navigator | Tys ir raksteits cytai Navigator versejai voi cytai juo spraudņu saskarnis versejai, i tys nateik īluodāts |
| Īslāgts puorstartejūt, Izslāgts puorstartejūt, Nūjimts puorstartejūt, *verseja* puorstartejūt | Maiņa, kas gaida, kod Navigator suoks vēļreiz |

Rindys zam saroksta ir par spraudni zam kursora: kāpēc tys naizadeve voi ir izlaists, ka tai, tod juo apraksts, juo
kategoreja i birkys, tod nu kurīnis tys ir: instalejs Navigator, instalāts ar pip, voi direktoreja `plugins/` blokus
`navigator.ini`.

| Poga | Kū dora |
|---|---|
| Īslēgt, Atslēgt | Īslādz voi izslādz spraudni nu nuokušuos palaišonys. Tys teik īraksteits `navigator.ini`, zam `[plugins]` |
| Nūjimt | Nūjam spraudni, kū instaleja Navigator, i vaicoj, voi nūjimt ari juo īstatejumus, juo tabulys datubazē i juo failus. Spraudni, instalātu ar pip, nūjam ar pip; tū, kas ir `plugins/`, dzēšūt juo direktoreju |
| Instalēt | Instalej spraudni nu faila voi adresis (skotit zamuok) |
| Katalogs | Attaisa [katalogu](#katalogs) |
| Īstatejumi | Attaisa spraudņa lopu `Īstatejumi > Īstatejumi`, struodojūšam spraudnim, kam taida ir |
| Kāpēc | Spraudnim, kas naizadeve voi ir izlaists: [kāpēc](#kod-spraudnis-naizadūd), pylnā |
| Puorstartēt | Palaiž Navigator vēļreiz, paturūt lūgus dorbavērsmā, lai maiņys suoktu struoduot. Tys vaicoj par nasaglobuotim tekstim i dorbu fonā, taipat kai izejūt |
| Aiztaisit | Aiztaisa lūgu. Tys, kū izdareja pogys, palīk |

## Kod spraudnis naizadūd

`Kāpēc` attaisa lūgu ar īmeslu, kāpēc spraudnis naizadeve, i zam tuo zinuojumu, kū Navigator īraksteja `errors.log`
(blokus sovai datubazei), kod spraudnis izmete kļaudu, kamār tū importeja, registreja voi palaide: kļaudu i koda
rindys, nu kurom tei ruodās, pādejuo rinda – poša kļauda. `Kopēt` līk īmeslu i zinuojumu storpliktuvē, lai tū
nūsyuteitu tam, kas spraudni uzturi. Spraudnim, kas tyka izlaists, īprīkš kai struoduoja kaut kaids juo kods (juo
`plugin.toml` nabeja nūlasams, voi tys ir cytam Navigator), zinuojuma nav: īmesls ir vyss, kas ir.

Bīžuokī īmesli:

| Īmesls | Kū dareit |
|---|---|
| `loading: ModuleNotFoundError: No module named ...` | Spraudnim vajag bibliuotekys, kura nav instalāta. Instalejit jū vēļreiz nu kataloga, kas instalej, kū jam vajag, voi instalejit bibliuoteku |
| `... is not an installed package` | Īejis punkts nūsauc pakotni, kuru Python naatrūn: spraudnis, nūjimts ar pip, bet na leidz golam. Instalejit vēļreiz voi nūjemit jū ar pip |
| `... has the id` | Divim spraudnim ir vīns i tys pats identifikators; pyrmais atrostais teik īluodāts, ūtrais izlaists |

## Katalogs

`Katalogs` nūlasa spraudņu indeksu, tū spraudņu sarokstu, kurus ir izlasejuši Navigator uzturātuoji, i ruoda jūs režgī
tik lelā, cik ļaun ekrans. Rakstit `Meklēt` (voi vīnkuorši rakstit režgī), lai palyktu spraudni, kurim ir kotrs
īrakstejais vuords vuordā, aprakstā voi birkuos. `Kategoreja` patur vīna vaida spraudņus: faili i diski, skotuoji i
dokumenti, izstruode, sistema, multimedeja, produktivitate, MI, spēlis, voi vysi. Kotrā rindā ir:

| Kolona | Kū ruoda |
|---|---|
| Stuovūklis | *Instalāts*, *Atjaunynuojums* (ir izguojs jaunuoks laidīņs na jiusejais), *Nav pīejams* (nivīns laidīņs naderēs itam Navigator, Python voi datoram), voi nikas: nav instalāts |
| Spraudnis, Vuords | Spraudņa identifikators i juo vuords |
| Kategoreja | Kaida vaida spraudnis tys ir (pītīkami plotā ekranā; cytaiž tys ir ruodeits zam režga) |
| Jaunuokuo | Juo jaunuokais laidīņs, kas der itam Navigator, Python i datoram |
| Instalāts | Verseja, kura jums ir, ka ir |
| Apraksts | Kū tys dora (pītīkami plotā ekranā; cytaiž tys ir ruodeits zam režga) |

Instalāti spraudni teik zeimāti saroksta izceļšonys kruosā, atjaunynuojumi trekni, a napīejamī bleži. Uzklikškinit
kolonys viersrokstam, lai kuortuotu piec tuos, i vēļreiz, lai apgrīztu. Rinda viers režga skaita saroksteitūs spraudņus,
cik nu jūs ir instalāti i cik jim ir atjaunynuojums. Zam režga ir spraudņa zam kursora apraksts, juo kategoreja i birkys,
i kas nu tuo ir instalāts.

Poga blokus tam pasoka, kū jei dareis: `Instalēt` instalej jaunuokū dereigū laidīni, `Atjaunynuot` nūmaina ar tū jiusu
verseju, a kod jums ir jaunuokuo, iz juos ir raksteits `Instalāts` (i jei nikuo nadora). Dubultklikšķs iz rindys voi
`Enter` iz juos dora tū pošu. Katalogs palīk attaiseits, juo rinda palīk *Instalāts*, tai ka varit īt pi nuokušuo
spraudņa. `Atjaunynuot vysus`, augšā, atjaunynoj kotru spraudni, kam ir atjaunynuojums, vīnu piec ūtra zam progresa
juoslys; `Atceļt` apsastuoj, kod spraudnis, kū instalej, ir gotovs, i spraudnis, kas naizadeve, teik nūsaukts beiguos,
kamār puorejī tūmār atjaunynojās. Tys, kas ir instalāts, struodoj nu Navigator nuokušuos palaišonys: aiztaisūt katalogu,
var tikt atpakaļ Spraudņu lūgā, kur tū padora `Puorstartēt`.

Kotrs spraudnis i kotra bibliuoteka, kuruos jam vajag, teik nūluodāti i puorbaudeiti pret kontrolsumu, kū dūd indekss;
fails, kas atsaškir, teik atraideits. Indekss ir paraksteits, i Navigator puorbauda parakstu, kod ir instalāts `gpg`.
Kod rinda kataloga apakšā soka, ka indekss nav puorbaudeits, Navigator tuo navarēja puorbaudeit, i paļaunās iz drūšu
savīnuojumu i kontrolsumom.

## Instalēšona nu faila

`Instalēt` prosa spraudņa wheel (`.whl` failu), juo pakotnis `.zip` voi kaida nu jūs `https://` adresi. Nivīns nav
puorskatejs spraudņa, kas instalāts itaidā veidā, tuopēc Navigator vaicoj, īprīkš kai jū instalēt.

## Nu komandrindys

Komanda `nav plugin` dora tū pošu, naattaisūt Navigator:

```
nav plugin list                    vysi spraudni i jūs stuovūklis
nav plugin search WORDS            kataloga spraudni ar tim vuordim (--category ID: vīna vaida)
nav plugin install NAME            spraudnis nu kataloga (NAME==VERSION vīnam laidīņam)
nav plugin install FILE.whl        spraudnis nu faila voi https:// adresis, piec vaicuošonys
nav plugin update                  jaunuoki laidīni tam, kū instaleja katalogs
nav plugin disable NAME            i enable
nav plugin remove NAME             --purge nūjam ari jō īstatejumus, tabulys i failus
nav plugin info NAME               kū spraudnis soka par sevi i kur tys ir
```

`nav --no-plugins` palaiž Navigator bez nivīna spraudņa, kas paleidz, kod spraudnis naļaun Navigator struoduot.

## Kur spraudni teik glabuoti

Navigator globuoj spraudņus, kurus instalej, `~/.local/share/navigator/plugins/` (zam `$XDG_DATA_HOME`, kod tys ir
īstateits), a spraudņa pošys failus `~/.local/share/navigator/plugin-data/`. Navigator naīlod nivīna spraudņa nu
direktorejis, kuru var maineit cyts lītuotuojs. Spraudņa paleiga lopys ir saroksteitys ituo paleiga satura lopā, zam
*Spraudni*.
