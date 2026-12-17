# Git

Shtojca git i sjell git-in Navigator-it: gjendjen e çdo skedari dhe degën në panele, si dhe mjetet git të PyCharm --
historinë e një depoje me degët e saj, një dritare për të shtuar ndryshimet në indeks dhe për të bërë commit, dhe
kutinë e degëve. Ajo punon me depon ku ndodhet paneli aktiv dhe e ekzekuton vetë komandën `git`, ndaj i duhet vetëm
git i instaluar dhe asgjë tjetër.

| Komanda | Tasti | Çfarë hap |
|---|---|---|
| `Mjetet > Shtojcat > Git > Regjistri` | `Ctrl+Shift+G` | [Regjistri](#regjistri) |
| `Mjetet > Shtojcat > Git > Commit...` | `Alt+Shift+G` | [Dritarja e commit-it](#dritarja-e-commit-it) |
| `Mjetet > Shtojcat > Git > Degët...` | `Ctrl+Shift+B` | [Degët](#degët) |

Një tast që e përdor tashmë një shtojcë tjetër ose tastet tuaja të shkurtra lihet i lirë;
`Opsione > Konfigurimi > Tastet e shkurtra` i tregon tastet e dritareve nën *Regjistri Git* dhe *Commit Git*. Jashtë
një depoje komandat janë gri dhe menyja thotë pse. Menyja e kontekstit e një skedari në panel (me klikim të djathtë,
nën *Shtojcat*) ka *Git: historia e këtij skedari*, që hap regjistrin vetëm të atij skedari.

## Regjistri

Degët janë në të majtë: *Të gjitha degët*, ajo që është aktive (*HEAD*), degët lokale, ato të largëta sipas depos së
largët, dhe etiketat. `Enter` mbi njërën tregon historinë e saj.

Commit-et janë në të djathtë, më i riu sipër, secili me grafikun e commit-eve, degët dhe etiketat që ndodhen te ai,
subjektin, autorin, datën dhe hash-in e shkurtër. Ajo që shtypni shkon te rreshti *Filtri* mbi to, i cili mban vetëm
commit-et, subjekti, autori ose hash-i i të cilëve përmban çdo fjalë të shtypur. Regjistri lexon aq commit-e sa thotë
`Opsione > Cilësimet > Git` (1000 në fillim).

Nën commit-et ndodhen ai nën kursor (hash-i, autori, data dhe i gjithë mesazhi i tij) dhe skedarët që ai ndryshoi.
`Enter` ose `F3` mbi një skedar e tregon atë krah për krah me versionin e tij para commit-it.

| Tasti | Çfarë bën |
|---|---|
| `Tab`, `Shift+Tab` | Lëviz midis degëve, commit-eve dhe skedarëve |
| `Enter` | Mbi një degë, tregon historinë e saj; mbi një commit, shkon te skedarët e tij; mbi një skedar, tregon ndryshimet e tij |
| `F3` | Skedari nën kursor pranë versionit të tij para commit-it |
| `Ctrl+A` | Historia e të gjitha degëve |
| `Ctrl+R` | Lexon sërish depon |
| `Esc` | Mbyll dritaren |

## Dritarja e commit-it

Ndryshimet në pemën e punës, nën *Konflikte*, *Në indeks*, *Ndryshime* dhe *Të pandjekura*, secili skedar me shkronjën
që i japin panelet: `M` i ndryshuar, `A` i shtuar, `D` i fshirë, `R` i riemërtuar, `?` i pandjekur, `U` në konflikt.
Një skedar i ndryshuar si në atë që është në indeks, ashtu edhe pas saj, shfaqet dy herë.

| Tasti | Çfarë bën |
|---|---|
| `Space`, `Ins` | Shton në indeks skedarin nën kursor, ose e heq nga indeksi nëse është aty; mbi titullin e një grupi, të gjithë grupin. Shtimi në indeks i një skedari në konflikt e shënon atë si të zgjidhur |
| `Gray +`, `Gray -` | Shton në indeks çdo ndryshim, heq gjithçka nga indeksi |
| `Enter`, `F3` | Skedari pranë versionit të tij tjetër: një skedar në indeks pranë atij të HEAD, të tjerët pranë atij në indeks |
| `F4` | Redakton skedarin |
| `Ctrl+Enter` | Bën commit |
| `Ctrl+R` | Lexon sërish pemën e punës |

Shkruani mesazhin në rreshtin *Mesazhi*, ose të gjithin në redaktuesin e Navigator me *Mesazhi...*: ruajeni aty dhe
dritarja e merr mbrapsht. Shënoni *Ndrysho* për të ndryshuar commit-in e fundit në vend që të bëni një të ri; një
mesazh bosh atëherë mbushet me atë të commit-it të fundit. *Commit* është gri derisa diçka të jetë në indeks dhe të
ketë një mesazh. *Rikthe...* i kthen mbrapsht, pasi pyet, ndryshimet e skedarit nën kursor (ose të një grupi të tërë,
mbi titullin e tij); skedarët që git nuk i ndjek mbeten të paprekur.

Dritarja e lexon sërish pemën e punës sa herë që Navigator ruan një skedar ose përfundon një kopjim, zhvendosje ose
fshirje.

Shtojca të tjera mund t'i shtojnë menysë *Git* të dritares mënyra për të shkruar mesazhin: *Sugjero mesazh
(Asistenti)...* i shtojcës assistant shkruan një mesazh nga ajo që është në indeks.

## Degët

Një kuti me degët: titulli i saj është dega aktive, pastaj vijnë *Degë e re...*, *Kalo te etiketa ose rishikimi...*,
degët lokale dhe ato të largëta. Zgjedhja e një dege hap atë që mund t'i bëhet:

- *Kalo* kalon te ajo. Një degë e largët merret si një degë e re lokale që e ndjek atë.
- *Degë e re nga...* krijon një degë që nis aty dhe kalon te ajo.
- *Bashko në të tanishmen* e bashkon atë në degën aktive. Kur bashkimi ndalet në konflikte, një kuti e thotë këtë:
  zgjidhini ato, shtojini skedarët në indeks te dritarja e commit-it dhe bëni commit.
- *Riemërto...* riemërton një degë lokale.
- *Fshi* fshin një degë lokale pasi pyet. Një degë, commit-et e së cilës nuk janë në asnjë degë tjetër, fshihet vetëm
  pas një pyetjeje të dytë.

Kur git refuzon (për shembull, kur ka ndryshime në pemën e punës që një kalim do t'i mbishkruante), shfaqet mesazhi i
tij. Pas çdo ndryshimi, panelet dhe dritaret e hapura të shtojcës e lexojnë sërish depon.

## Gjendja në panele

Në një pemë pune git, çdo skedar dhe dosje që liston një panel mbaron me një shkronjë, me ngjyrat e zërave *VCS* te
`Opsione > Ngjyrat`:

| Shkronja | Kuptimi |
|---|---|
| `M` | I ndryshuar |
| `A` | I shtuar (në indeks) |
| `D` | I fshirë |
| `R` | I riemërtuar ose i kopjuar |
| `?` | I pandjekur |
| `!` | I shpërfillur |
| `U` | I pabashkuar: një konflikt për t'u zgjidhur |

Një dosje merr shkronjën më të fortë të asaj që ka ndryshuar brenda saj (`U`, pastaj `M`, `D`, `R`, `A`, `?`); një
skedar i shpërfillur nuk thotë asgjë për dosjen e tij. Titulli i panelit emërton degën, me sa është përpara dhe pas
upstream-it të saj (`main ↑2↓1`; një HEAD i shkëputur tregon commit-in e vet), dhe këshilla e titullit thotë të njëjtën
gjë me fjalë. Dega i lë vend shtegut para se ky të shkurtohej aq sa të mos lexohej.

Git lexohet pas çdo listimi, në fillin e vetë shtojcës, ndaj një `git status` i ngadaltë nuk e mban kurrë një panel në
pritje. Me *Rifresko panelet vetë* të aktivizuar (`Opsione > Menaxheri i skedarëve > Cilësime`), një `git add` ose
`git commit` i bërë jashtë Navigator shihet menjëherë. Lexohet vetëm disku lokal, kurrë një arkiv ose një listë
*Gjej:*.

## Cilësimet

`Opsione > Cilësimet > Git`:

| Cilësimi | Çfarë bën |
|---|---|
| *Commit-e të lexuara njëherësh* | Sa commit-e lexon regjistri |
| *Vizato grafikun e commit-eve* | Grafiku pranë subjekteve |
| *Hape regjistrin në të gjitha degët* | Regjistri nis me historinë e të gjitha degëve, përndryshe me degën aktive |
| *Gjendja e Git* | Shkronja e çdo skedari dhe dega në panele ([Gjendja në panele](#gjendja-në-panele)) |
