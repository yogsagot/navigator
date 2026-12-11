# Shtojcat

Një shtojcë është kod i shkruar nga dikush tjetër, jo nga autorët e Navigator-it, të cilin Navigator e ngarkon kur
niset. Një shtojcë mund të shtojë komanda, zëra menyje, dritare, cilësime, kolona paneli, lidhje dhe formate
arkivash, ose të refuzojë një veprim (një shtojcë mund të pengojë, për shembull, fshirjen e disa skedarëve).
Shtojcat nuk janë pjesë e DOS Navigator, i cili nuk kishte asnjë.

**Një shtojcë punon me të drejtat tuaja**: mund të lexojë dhe të ndryshojë gjithçka që mund të lexoni dhe ndryshoni
ju. Instaloni shtojca nga katalogu, shtojcat e të cilit i ka lexuar dikush, ose nga njerëz që u besoni.

Çdo ndryshim në shtojca hyn në fuqi herën tjetër që niset Navigator. Navigator nuk ngarkon dhe nuk shkarkon kurrë
një shtojcë ndërsa punon.

## Ku shtojnë shtojcat në menytë

Shtojcat nuk i zgjatin menytë e Navigator-it. Një lojë ndodhet te `≡ > Lojëra`, që zë vendin e *Loja* sapo të
instalohet një shtojcë loje, me lojën e vetë Navigator-it të parën. Ajo që një shtojcë shton në një meny tjetër
ndodhet në nënmenynë *Shtojcat* të asaj menyje (`Mjetet > Shtojcat`, `Disku > Shtojcat`), ashtu si ajo që shton në
një meny të klikimit të djathtë ndodhet në nënmenynë *Shtojcat* të asaj menyje. Secila shfaqet vetëm kur ndonjë
shtojcë ka vënë diçka në të.

Një veçori që ishte pjesë e Navigator-it para se të bëhej një nga [shtojcat e vetë
Navigator-it](#shtojcat-e-vetë-navigator-it) e ruan vendin e vjetër: *Skedari > Projektet*, *Skedari > Kodimi >
Enkriptimi*, *Redaktuesi > Opsione > Parapamje anësore*, *Redaktuesi > Serveri i gjuhës*, *Disku > Madhësia e dosjeve*, dhe zërat e *Mjetet > Lidhje* dhe të *Mjetet > Guaskë e largët*.

## Shtojcat e vetë Navigator-it

Edhe këto shtojca i shkruajnë autorët e Navigator-it, por ato nuk janë pjesë e paketave të Navigator-it: instaloni
njërën nga [katalogu](#katalogu) ose me `nav plugin install ID`. Pasi instalohet, manuali i saj renditet nën
*Shtojcat* në fund të përmbajtjes së Ndihmës.

| Shtojcë | Çfarë shton |
|---|---|
| `ftp`, `smb`, `s3`, `rclone` | Shërbyes FTP dhe FTPS, ndarje Windows dhe Samba, Amazon S3 dhe hapësira ruajtjeje të përputhshme, dhe çdo depo të largët që ka rclone |
| `containers`, `k8s` | Kontejnerë Docker dhe Podman, pajisje Android përmes adb, pod-e Kubernetes |
| `documents` | reStructuredText, PDF, EPUB, Word, OpenDocument dhe të tjerë, të shfaqur si faqe nga `F3` |
| `encryption` | *Skedari > Kodimi > Enkriptimi*, me GnuPG ose age |
| `dirsizes` | *Disku > Madhësia e dosjeve*: çfarë e zë hapësirën nën një dosje |
| `preview` | *Redaktuesi > Opsione > Parapamje anësore*: Shfaq një tekst Markdown ose HTML të përpunuar pranë tij |
| `lsp` | *Redaktuesi > Serveri i gjuhës*: Hap tekstin në serverin e gjuhës që lsp.ini cakton për të |
| `api` | *Mjetet > Shtojcat > Klienti API*: Kërkesa HTTP të dërguara dhe të mbajtura ashtu si i mban Bruno, me mjedise dhe historik; importim nga Postman, OpenAPI dhe cURL |
| `irc` | *Mjetet > Shtojcat > Klienti IRC*: IRC ashtu si e flet mIRC, një skedë për çdo kanal dhe bisedë private, me regjistra dhe transferime skedarësh DCC |
| `projects` | *Skedari > Projektet*: pema e një dosjeje pranë redaktorit, skedarët e saj në skeda |
| `processes`, `services` | Lista e proceseve dhe monitori i sistemit; shërbimet e sistemit |
| `git`, `vcs` | Regjistri, commit-et dhe degët e git; shkronja gjendjeje për git, Mercurial, Subversion dhe Jujutsu |

Katalogu rendit të tjerat: kopje rezervë, fotografi gjendjeje, kasaforta, etiketa, foto, muzikë, mjete PDF, një
luajtës muzike, punë cron, një ndarje në ueb, një asistent dhe lojëra.

## Kutia e shtojcave

`Opsione > Shtojcat` rendit çdo shtojcë, me versionin dhe gjendjen e saj:

| Gjendja | Çfarë do të thotë |
|---|---|
| Po punon | E ngarkuar dhe në punë |
| Joaktiv | E çaktivizuar; Navigator nuk e ngarkon |
| Dështoi | Shkaktoi një gabim gjatë ngarkimit ose nisjes, dhe u la jashtë. Rreshtat nën listë thonë së pari pse; [`Pse`](#kur-dështon-një-shtojcë) tregon gjithë raportin |
| Jo për këtë Navigator | U shkrua për një version tjetër të Navigator-it, ose të ndërfaqes së tij për shtojca, dhe nuk ngarkohet |
| Aktive pas rinisjes, Joaktive pas rinisjes, Hiqet pas rinisjes, *versioni* pas rinisjes | Një ndryshim që pret që Navigator të niset sërish |

Rreshtat nën listë kanë të bëjnë me shtojcën nën kursor: pse dështoi ose u la jashtë, nëse ndodhi kështu, pastaj
përshkrimi i saj, kategoria dhe etiketat, pastaj nga vjen: e instaluar nga Navigator, e instaluar me pip, ose një
dosje në `plugins/` pranë `navigator.ini`.

| Butoni | Çfarë bën |
|---|---|
| Aktivizo, Çaktivizo | E aktivizon ose e çaktivizon shtojcën nga nisja tjetër. Shkruhet në `navigator.ini`, nën `[plugins]` |
| Hiq | Heq një shtojcë që e instaloi Navigator, dhe pyet nëse duhen hequr edhe cilësimet e saj, tabelat e saj në bazën e të dhënave dhe skedarët e saj. Një shtojcë e instaluar me pip hiqet me pip; një në `plugins/` duke fshirë dosjen e saj |
| Instalo | Instalon një shtojcë nga një skedar ose një adresë (shih më poshtë) |
| Katalogu | Hap [katalogun](#katalogu) |
| Cilësimet | Hap faqen e shtojcës te `Opsione > Cilësimet`, për një shtojcë në punë që ka një të tillë |
| Pse | Për një shtojcë që dështoi ose u la jashtë: [pse](#kur-dështon-një-shtojcë), të plotë |
| Rinis tani | E nis Navigator sërish, duke mbajtur dritaret në tryezë, që ndryshimet të hyjnë në fuqi. Pyet për tekstet e paruajtura dhe punën në sfond njësoj si kur dilni |
| Mbyll | Mbyll kutinë. Ajo që bënë butonat mbetet |

## Kur dështon një shtojcë

`Pse` hap një kuti me arsyen pse dështoi shtojca dhe, nën të, raportin që Navigator shkroi në `errors.log` (pranë
bazës së tij të të dhënave) kur shtojca shkaktoi një gabim ndërsa importohej, regjistrohej ose nisej: gabimin dhe
rreshtat e kodit nga erdhi, rreshti i fundit vetë gabimi. `Kopjo` e vendos arsyen dhe raportin në kujtesën e
fragmenteve, për t'ia dërguar atij që mirëmban shtojcën. Një shtojcë e lënë jashtë para se të ekzekutohej ndonjë
pjesë e kodit të saj (`plugin.toml` i saj nuk mund të lexohej, ose është për një Navigator tjetër) nuk ka raport:
arsyeja është gjithçka që ka.

Arsye të zakonshme:

| Arsyeja | Çfarë të bëni |
|---|---|
| `loading: ModuleNotFoundError: No module named ...` | Shtojca ka nevojë për një librari që nuk është e instaluar. Riinstalojeni nga katalogu, që instalon atë që i duhet, ose instaloni librarinë |
| `... is not an installed package` | Një pikë hyrjeje emërton një paketë që Python nuk e gjen: një shtojcë e hequr me pip, por jo plotësisht. Riinstalojeni ose hiqeni me pip |
| `... has the id` | Dy shtojca kanë të njëjtin id; ngarkohet e para që gjendet dhe tjetra lihet jashtë |

## Katalogu

`Katalogu` lexon indeksin e shtojcave, listën e shtojcave që i kanë lexuar mirëmbajtësit e Navigator-it, dhe i
shfaq në një rrjetë aq të madhe sa e lejon ekrani. Shtypni te `Gjej` (ose thjesht shtypni në rrjetë) që të mbeten
shtojcat që kanë çdo fjalë të shtypur në emër, përshkrim ose etiketa. `Kategoria` mban ato të një lloji: skedarë
dhe disqe, shikues dhe dokumente, zhvillim, sistemi, multimedia, produktivitet, IA, lojëra, ose të gjitha. Çdo
rresht tregon:

| Kolona | Çfarë tregon |
|---|---|
| Gjendja | *E instaluar*, *Përditësim* (ka dalë një version më i ri se i juaji), *Jo e disponueshme* (asnjë version nuk i përshtatet këtij Navigator-i, Python-i ose kompjuteri), ose asgjë: e painstaluar |
| Shtojcë, Emri | id-ja e shtojcës dhe emri i saj |
| Kategoria | Çfarë lloj shtojce është (në një ekran mjaft të gjerë; përndryshe shfaqet nën rrjetë) |
| Më e reja | Versioni i saj më i ri që i përshtatet këtij Navigator-i, Python-i dhe kompjuteri |
| E instaluar | Versioni që keni, nëse keni |
| Përshkrimi | Çfarë bën (në një ekran mjaft të gjerë; përndryshe shfaqet nën rrjetë) |

Shtojcat e instaluara vizatohen me ngjyrën e theksimit të listës, përditësimet me të trasha, dhe ato jo të
disponueshme të zbehta. Klikoni titullin e një kolone për të renditur sipas saj, dhe sërish për ta përmbysur. Rreshti
mbi rrjetë numëron shtojcat e renditura, sa janë të instaluara dhe sa kanë përditësim. Nën rrjetë është përshkrimi i
shtojcës te kursori, kategoria dhe etiketat e saj, dhe çfarë është instaluar prej saj.

Butoni pranë thotë çfarë do të bëjë: `Instalo` instalon versionin më të ri të përshtatshëm, `Përditëso` e zëvendëson
versionin tuaj me të, dhe shkruan `E instaluar` (dhe nuk bën asgjë) kur keni më të renë. Klikimi i dyfishtë mbi një
rresht, ose `Enter` mbi të, bën të njëjtën gjë. Katalogu mbetet i hapur, rreshti i tij bëhet *E instaluar*, kështu
që mund të vazhdoni me shtojcën tjetër. `Përditëso të gjitha`, lart, përditëson çdo shtojcë që ka përditësim, njërën
pas tjetrës nën një shirit përparimi; `Anulo` ndalon sapo të mbarojë shtojca që po instalohet, dhe një shtojcë që
dështon përmendet në fund, ndërsa të tjerat përditësohen gjithsesi. Ajo që instalohet punon nga nisja tjetër e
Navigator-it: mbyllja e katalogut ju kthen te kutia e shtojcave, ku këtë e bën `Rinis tani`.

Çdo shtojcë dhe çdo librari që i duhet shkarkohet dhe kontrollohet sipas shumës së kontrollit që jep indeksi; një
skedar që ndryshon refuzohet. Indeksi është i nënshkruar, dhe Navigator e kontrollon nënshkrimin kur është i
instaluar `gpg`. Kur rreshti në fund të katalogut thotë se indeksi nuk është i verifikuar, Navigator nuk mundi ta
kontrollonte, dhe mbështetet te lidhja e sigurt dhe te shumat e kontrollit.

## Instalimi nga një skedar

`Instalo` kërkon wheel-in e një shtojce (një skedar `.whl`), një `.zip` të paketës së saj, ose një adresë
`https://` të cilitdo prej tyre. Askush nuk e ka shqyrtuar një shtojcë të instaluar kështu, prandaj Navigator pyet
para se ta instalojë.

## Nga rreshti i komandave

Komanda `nav plugin` bën të njëjtën gjë pa e hapur Navigator:

```
nav plugin list                    çdo shtojcë dhe gjendja e saj
nav plugin search WORDS            shtojcat e katalogut me ato fjalë (--category ID: të një lloji)
nav plugin install NAME            një shtojcë nga katalogu (NAME==VERSION për një version të caktuar)
nav plugin install FILE.whl        një shtojcë nga një skedar ose adresë https://, pasi pyet
nav plugin update                  versione më të reja të asaj që instaloi katalogu
nav plugin disable NAME            dhe enable
nav plugin remove NAME             --purge heq edhe cilësimet, tabelat dhe skedarët e saj
nav plugin info NAME               çfarë thotë shtojca për veten, dhe ku ndodhet
```

`nav --no-plugins` e nis Navigator pa asnjë shtojcë, gjë që ndihmon kur një shtojcë e pengon Navigator të punojë.

## Ku mbahen shtojcat

Navigator i mban shtojcat që instalon në `~/.local/share/navigator/plugins/` (nën `$XDG_DATA_HOME` kur ajo është
caktuar), dhe skedarët e vetë një shtojce në `~/.local/share/navigator/plugin-data/`. Navigator nuk ngarkon asnjë
shtojcë nga një dosje që mund ta ndryshojë një përdorues tjetër. Faqet e ndihmës së një shtojce renditen në faqen e
përmbajtjes së kësaj ndihme, nën *Shtojcat*.
