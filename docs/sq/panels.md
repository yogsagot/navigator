# Panelet

Menaxheri i skedarëve shfaq dy panele krah për krah, secili me skedarët e një dosjeje. Njëri prej tyre është aktiv:
ai ka shiritin e kursorit, komandat veprojnë mbi skedarët e tij dhe zakonisht propozojnë dosjen e panelit tjetër si
vendin ku vendoset rezultati.

![Një panel: së pari dosjet, pastaj skedarët me madhësitë e tyre dhe tri rreshta për skedarin nën kursor](shots/panel.svg)

## Lëvizja

| Tasti | Çfarë bën |
|---|---|
| `Tab` | Kalon te paneli tjetër |
| `Up`, `Down`, `PgUp`, `PgDn`, `Home`, `End` | Lëvizin kursorin |
| `Enter` | Hyn në një dosje ose në një arkiv, nis një program ose hap një skedar |
| `Backspace`, `Ctrl+PgUp` | Shkon te dosja mëmë |
| `Ctrl+\` | Shkon te dosja rrënjë |
| `Ctrl+R` | Lexon dosjen sërish |
| `Alt+Backspace` | Liston dosjet ku keni qenë |
| `Alt+=` | Shfaq të njëjtën dosje në panelin tjetër |
| `Ctrl+U` | Këmben dy panelet |

Shkronjat që shtypni shkruhen në rreshtin e komandave nën panele; shihni [rreshtin e komandave](console.md).

Një panel e lexon vetë dosjen sërish kur diçka ndryshon në të.

## Pamjet

`Ctrl+Y` kalon nëpër tri pamjet e një paneli:

![Një panel në pamjen e detajuar: emri, madhësia, atributet dhe data e secilit skedar në kolona](shots/panel-detailed.svg)

- *E thjeshtë*: emrat dhe madhësitë.
- *E detajuar*: emrat me madhësinë, atributet, pronarin dhe datën në kolona. `Alt+K` zgjedh kolonat.
- *Lista*: vetëm emrat, në disa kolona.

Në pamjen e thjeshtë dhe në atë të detajuar `Left` dhe `Right` lëvizin emrat e gjatë. Në pamjen e detajuar një klikim
mbi titullin e një kolone rendit sipas asaj kolone, dhe një klikim i dytë e kthen renditjen mbrapsht.

`Ctrl+H` shfaq ose fsheh skedarët e fshehur, dhe `Alt+I` shfaq ose fsheh rreshtat nën listë.

## Renditja

`Alt+B` zgjedh renditjen e një paneli: sipas emrit, shtesës, madhësisë, kohës, atributeve, pronarit ose llojit, në
secilin drejtim, ose pa renditje. Dosjet listohen para skedarëve.

## Shënimi i skedarëve

Komandat veprojnë mbi skedarët e shënuar, ose mbi skedarin nën kursor kur asnjë nuk është shënuar.

| Tasti | Çfarë bën |
|---|---|
| `Ins`, ose `Space` kur rreshti i komandave është bosh | Shënon ose heq shënimin e skedarit dhe zbret një rresht |
| `Gray +` | Shënon skedarët që përputhen me një maskë |
| `Gray -` | Heq shënimin e skedarëve që përputhen me një maskë |
| `Gray *` | Përmbys shënimet |
| `Ctrl+A` | Shënon gjithçka |

Me miun, butoni i mesit shënon një skedar, dhe zvarritja me të shënon çdo skedar që kalohet. `Shift` ose `Ctrl` me
një klikim të majtë shënon nga kursori deri te skedari i klikuar.

Rreshtat nën listë tregojnë sa skedarë janë shënuar dhe madhësinë e tyre totale.

## Kërkimi i shpejtë

`Ctrl+S` nis një kërkim sipas emrit: shkruani shkronjat e para dhe kursori shkon te emri i parë që fillon me to.
`Ctrl+S` përsëri shkon te tjetri. `Esc` e mbyll kërkimin; çdo tast tjetër e mbyll dhe bën atë që bën zakonisht,
prandaj `Enter` hyn drejtpërdrejt në dosjen e gjetur.

## Kopjimi përmes kujtesës

`Ctrl+C` kopjon shënimin dhe `Ctrl+X` e pret; `Ctrl+V` në një dosje tjetër i ngjit skedarët aty, duke pyetur siç
bëjnë [Kopjimi dhe zhvendosja](file-operations.md#kopjo-dhe-zhvendos). `Esc` i harron skedarët. Këta taste veprojnë mbi
panelin kur rreshti i komandave është bosh.

## Ana tjetër

Ana që nuk është aktive mund të shfaqë diçka tjetër në vendin e panelit:

| Tasti | Çfarë shfaq |
|---|---|
| `Ctrl+T` | Një pemë dosjesh |
| `Ctrl+Q` | Një pamje e shpejtë e skedarit nën kursor |
| `Ctrl+L` | [Informacion](#paneli-i-informacionit) për dosjen, diskun dhe skedarin nën kursor |

I njëjti tast e kthen panelin. `Ctrl+F1` dhe `Ctrl+F2` fshehin anën e majtë dhe atë të djathtë, `Ctrl+P` fsheh
anën që nuk është aktive, dhe `Alt+Left` e `Alt+Right` lëvizin ndarësin mes dy anëve.

`Alt+F12` kalon te kolonat Miller: një varg kolonash të ngushta, një për çdo dosje të rrugës, me një pamje paraprake
të asaj që është nën kursor.

![Kolonat Miller: dosja src, dosja navkit brenda saj me widget.py nën kursor, dhe fillimi i tekstit të widget.py](shots/miller.svg)

## Paneli i informacionit

`Ctrl+L` vendos informacionin për panelin aktiv në vendin e panelit tjetër, dhe `Ctrl+L` përsëri e kthen panelin.
Ai ndjek panelin aktiv ndërsa lëvizni:

![Paneli i informacionit: dosja dhe totalet e saj, skedari nën kursor me llojin, madhësinë, kohët, atributet, pronarin dhe lidhjet, madhësia e diskut, hapësira e lirë dhe etiketa, dhe memoria](shots/info-panel.svg)

- emri i dosjes, sa skedarë ka dhe madhësia e tyre;
- skedari nën kursor: lloji, madhësia, kohët, atributet, pronari, numri i lidhjeve dhe inode. Një figurë, një tingull,
  një video, një PDF dhe një program japin më shumë: madhësinë në piksele, kohëzgjatjen, rrjedhat, faqet ose
  bibliotekat që i duhen një programi. Ato që jepen për një tingull ose një video kërkojnë `ffprobe` të FFmpeg;
- sistemi i skedarëve ku ndodhet dosja: madhësia, hapësira e lirë, dhe pajisja ose etiketa e tij. Për një server,
  serveri dhe mënyra e lidhjes; për një arkiv, arkivi;
- memoria e kompjuterit, ajo që programet mund ta përdorin ende, dhe ajo që merr vetë Navigator;
- skedari i informacionit të dosjes, `DirInfo` ose `File_ID.DIZ`, kur ka të tillë.

Kur ka më shumë se sa nxë, `Tab` e kalon tastierën në të për ta lëvizur me shigjetat, `PgUp` dhe `PgDn`; rrota e
miut e lëviz gjithashtu. Faqja [Paneli i informacionit](settings.md#paneli-i-informacionit) e cilësimeve zgjedh cilat rreshta
shfaqen.

## Më shumë se një menaxher skedarësh

`Ctrl+F3` hap një dritare tjetër të menaxherit të skedarëve. Për kalimin mes dritareve shihni [Dritaret](windows.md).

## Maskat e skedarëve

Disa kuti pranojnë një maskë skedarësh. Një maskë është një ose më shumë modele të ndara me `;`, ku `*` zë çdo tekst
dhe `?` një shkronjë të çfarëdoshme. Një model që fillon me `-` përjashton atë që përputhet me të, dhe modeli i
fundit që përputhet me një emër vendos: `*;-*.bak` është çdo skedar përveç kopjeve rezervë.

## Opsionet e panelit

`Alt+S`, ose *Paneli > Cilëso panelin*, cakton si i liston skedarët paneli aktiv. Të njëjtat zgjedhje për çdo panel
të ri janë në faqen *Parazgjedhjet e panelit* të [cilësimeve](settings.md#parazgjedhjet-e-panelit).

- *Rendit sipas* zgjedh renditjen: sipas emrit, shtesës, madhësisë, kohës, atributeve, pronarit ose llojit, ose pa
  renditje. *Renditje e kundërt* e kthen mbrapsht.
- *Madhësia e dosjes* llogarit madhësinë e secilës dosje dhe e shfaq.
- *Skedari aktual*, *Skedarët e përzgjedhur*, *Totalet* dhe *Hapësira e lirë* zgjedhin rreshtat që shfaqen nën listë.
- *Theksimi i skedarëve* i ngjyros skedarët sipas llojit.
- *Ekzekutuesit së pari* dhe *Arkivat së pari* i listojnë ata skedarë para të tjerëve.
- *Maska* e kufizon panelin te skedarët që përputhen me një [maskë](#maskat-e-skedarëve).

## Filtri

`Alt+Del`, ose *Paneli > Përzgjedhja > Filtër i avancuar*, zgjedh cilët skedarë shfaq paneli sipas shtesave të tyre.
Kutia liston `*` dhe një maskë për çdo shtesë që gjendet në dosje.

![Kutia Filtri: një maskë për çdo shtesë në dosje, dy prej tyre të shënuara](shots/filter.svg)

- `Space` ose `Ins` shënon një maskë dhe kalon te tjetra. `+` i shënon të gjitha, `-` asnjë, dhe `*` përmbys shënimet.
- *Shfaq* bën që paneli të shfaqë maskat e shënuara, ose atë nën kursor kur asnjë nuk është shënuar.
- *Fshih* bën që paneli t'i lërë jashtë.
- *Mbyll* e mbyll kutinë. Ajo mbetet e hapur pas *Shfaq* dhe *Fshih*, kështu që mund të vazhdoni të zgjidhni.

Zgjedhja e `*` shfaq sërish gjithçka.

## Gjetja e skedarëve

`Alt+F7`, ose *Skedari > Gjej*, kërkon skedarë sipas emrit dhe sipas përmbajtjes.

![Kutia Gjej skedarin: një maskë skedarësh, teksti për të gjetur, opsionet dhe fusha e kërkimit](shots/find-file.svg)

- *Maska* është cilët emra të kërkohen. Një fjalë e thjeshtë pa `*` dhe pa pikë gjen çdo emër që fillon me të.
- *Gjej tekstin* e kufizon kërkimin te skedarët që përmbajnë tekstin. Lëreni bosh për të kërkuar vetëm sipas emrit.

### Opsionet

- *Kërkim i avancuar* zbaton edhe kufizimet e caktuara me butonin *Avancuar*.
- *Dallo shkronjat* dallon shkronjat e mëdha nga të vogla në tekst.
- *Kërkim rekursiv* kërkon edhe në nëndosje.
- *Fjalë të plota* kalon tekstin që është pjesë e një fjale më të gjatë.
- *Shprehje e rregullt* e lexon tekstin si shprehje të rregullt, të krahasuar nëpër rreshta.

### Fusha e kërkimit

- *I gjithë disku* kërkon në të gjithë diskun ku ndodhet paneli.
- *Dosja aktuale* kërkon në dosjen e panelit.
- *Të gjitha disqet* kërkon në çdo disk.

### Rezultatet

Skedarët e gjetur listohen në panel, me titullin *Gjej:* dhe maskën. Mund t'i shikoni, redaktoni, kopjoni dhe
fshini aty si çdo skedar tjetër; rreshti nën panel tregon në cilën dosje është secili. `Enter` mbi `..` kthehet te
dosja nga e keni nisur kërkimin.

### Kërkimi i avancuar

Butoni *Avancuar* cakton kufizime që zbatohen ndërsa *Kërkim i avancuar* është i shënuar:

- *Data pas* dhe *Data para* i kufizojnë skedarët sipas kohës kur janë ndryshuar. Datat shkruhen
  vit-muaj-ditë, si `2026-01-31`.
- *Madhësia më e madhe se* dhe *Madhësia më e vogël se* i kufizojnë sipas madhësisë.
- *Lloji* i kufizon te ekzekutuesit, lidhjet simbolike, skedarët e fshehur, skedarët vetëm për lexim, ose lidhjet e
  prishura.

*Pastroji* heq çdo kufizim.

### Zëvendësimi në skedarë

`Alt+Shift+F7` hap të njëjtën kuti me një rresht më shumë, *Zëvendëso me*. Ai i gjen skedarët në të njëjtën mënyrë
dhe zëvendëson tekstin në secilin prej tyre.

## Krijimi i një skedari liste

`Alt+L`, ose *Paneli > Krijo skedar liste*, shkruan emrat e skedarëve të shënuar në një skedar teksti.

![Kutia Krijo skedar liste: emri i listës, një veprim për çdo skedar dhe dy opsione](shots/make-list.svg)

- *Emri* është skedari që shkruhet. Nëse ekziston tashmë, pyeteni nëse ta zëvendësoni ose t'i shtoni në fund.
- *Veprimi*, kur plotësohet, e kthen listën në një skript: një rresht për skedar, me emrin e skedarit të vendosur në
  tekstin që jepni. Disa rreshta për skedar ndahen me `;`.
- *Ruaj shtigjet në skedarin e listës* shkruan shtigjet e plota të skedarëve, jo vetëm emrat.
- *Vendos automatikisht për shtigjet* shkruan një shteg vetëm për një skedar që nuk është në dosjen e skedarit të
  listës.

Në një veprim, këto zëvendësojnë pjesë të emrit të secilit skedar:

| Shkruani | Bëhet |
|---|---|
| `!` | Emri pa shtesën |
| `.!` | Shtesa, me pikën e saj |
| `!\` | Dosja e skedarit, që mbaron me `/` |
| `!/` | Dosja e skedarit, pa `/` në fund |
| `!!` | Një `!` |

Një veprim pa asnjë prej tyre merr emrin e skedarit të shtuar në fund: `cp` bëhet `cp emri`.

## Përzgjidh grupin

`Gray +` shënon skedarët e panelit që përputhen me një [maskë skedarësh](#maskat-e-skedarëve), dhe `Gray -` heq shënimin e
tyre. Ato janë gjithashtu *Përzgjidh grupin* dhe *Hiq zgjedhjen e grupit* në menynë *Paneli*.

![Kutia Përzgjidh, me një maskë skedarësh dhe opsionin Përveç maskës](shots/select-group.svg)

*Përveç maskës* e kthen maskën mbrapsht: shënohen ose çshënohen skedarët që ajo nuk i përputh.

## Cilësimi i kolonave

`Alt+K`, ose *Paneli > Cilëso kolonat*, zgjedh çfarë shfaq pamja e detajuar pranë çdo emri: *Madhësia*, *Atributet*,
*Lidhjet*, *Pronari* dhe *Data*.

![Kutia Cilësimi i kolonave, me Madhësia dhe Data të shënuara](shots/columns-setup.svg)

- *OK* shfaq kolonat që janë shënuar.
- *Shkurt* shfaq vetëm emrat.
- *Plotë* shfaq çdo kolonë përveç *Lidhjet*.

Kolonat me të cilat nis një panel i ri janë në faqen [Kolonat](settings.md#kolonat) të cilësimeve.

## Gjetja e dublikatave

*Paneli > Gjej dublikatat* kërkon nën dosjen e panelit skedarë me të njëjtën përmbajtje dhe i liston në panel, si një
kërkim.

![Kutia Gjej dublikatat: një maskë skedarësh për figura, një madhësi minimale dhe Kërko në nëndosje e shënuar](shots/find-duplicates.svg)

- *Maska* zgjedh cilët skedarë krahasohen.
- *Madhësia minimale* i lë jashtë skedarët më të vegjël.
- *Kërko në nëndosje* kërkon edhe në dosjet poshtë.

Grupet që humbasin më shumë vend vijnë të parat, dhe skedarët e një grupi qëndrojnë bashkë, kudo që të renditet
paneli. Asgjë nuk shënohet: shënoni kopjet që nuk i doni dhe fshijini me `F8`. Lidhjet simbolike anashkalohen, dhe
dy emra të lidhur fort të një skedari nuk llogariten si dublikata.

## Komandë në panel

`Alt+Y`, ose *Paneli > Komandë në panel*, ekzekuton një komandë guaske në dosjen e panelit dhe liston skedarët që
ajo printon, një emër skedari për rresht, si listën e panelit. Është për komandat që i përgjigjen pyetjes "cilët
skedarë?":

![Kutia Komandë në panel me git ls-files --modified të shkruar](shots/panelize.svg)

```sh
git ls-files -m
grep -l TODO *.py
```

Një rresht komande që fillon me `|` bën të njëjtën gjë pa kutinë.

## Historiku i dosjeve

`Alt+BkSp`, ose *Paneli > Historiku i dosjeve*, liston dosjet ku kanë qenë panelet, e fundit e para. *Shko te* e hap
dosjen nën kursor në panelin aktiv, dhe *Fshi hyrjen* e heq nga lista.

![Kutia Historiku i dosjeve: shtatë dosje, e vizituara e fundit e para, dhe butonat Shko te, Fshi hyrjen dhe Anulo](shots/directory-history.svg)

## Mbajtja mend e një dosjeje

*Paneli > Mbaje mend për këtë dosje* ruan renditjen, pamjen dhe maskën e skedarëve që paneli shfaq tani, dhe i
përdor sa herë që një panel është në atë dosje. *Edhe për nëndosjet* i shfaq në të njëjtën mënyrë të gjitha dosjet
poshtë saj, përveç kur njëra është mbajtur mend për vete.

*Lista e dosjeve të mbajtura mend* shfaq dosjet e mbajtura mend. `Enter` shkon te njëra, dhe `Del` e harron.
