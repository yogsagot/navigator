# Cilësimet

*Opsione > Cilësimet* mban të gjitha cilësimet në pesëmbëdhjetë faqe. `Ctrl+PgUp` dhe `Ctrl+PgDn` ndërrojnë faqet;
zërat nën *Opsione > Konfigurimi* dhe *Opsione > Menaxheri i skedarëve* e hapin kutinë në faqen e vet. Nëse e mbani
miun mbi një opsion, shfaqet çfarë bën ai.

*OK* i zbaton ndryshimet menjëherë dhe i shkruan në `navigator.ini`. *Anulo* i hedh poshtë.

![Kutia e cilësimeve në faqen Konfirmimet, me skedat e faqeve në krye](shots/settings.svg)

## Sistemi

![Kutia e cilësimeve në faqen Sistemi: opsionet, dosja e përkohshme, çfarë bëhet te një dështim i papritur, raporti i ngecjes dhe aksesi root](shots/settings-system.svg)

- *Redaktuesi i brendshëm* dhe *Shikuesi i brendshëm*: `F4` dhe `F3` përdorin redaktuesin dhe shikuesin e vetë
  Navigator. Kur janë çaktivizuar, ata nisin programin e emërtuar te `$EDITOR` dhe `$PAGER`.
- *Kujtesa e sistemit*: kopjon në kujtesën e desktopit dhe ngjit prej saj. Kur është çaktivizuar, Navigator mban një
  kujtesë të vetën.
- *Shfaq skedarët e fshehur*: një panel i ri shfaq skedarët e fshehur. `Ctrl+H` e ndërron për një panel.
- *Sinkronizo pas kopjimit*: çdo skedar i kopjuar shkruhet plotësisht në disk para se të llogaritet i përfunduar.
- *Terminali i brendshëm*: `Ctrl+O` shfaq konsolën brenda Navigator. Kur është çaktivizuar, ia dorëzon gjithë
  terminalin guaskës.
- *Dritare të zmadhuara* dhe *Dritare modale*: si hapet një komandë që ekzekutohet në dritare të vetën.
- *Dosja e përkohshme*: ku shkojnë skedarët e përkohshëm. E zbrazët do të thotë `$TMPDIR`.
- *Dështime të papritura*: një gabim i papritur ose shfaq një mesazh me hollësitë e tij, ose e mbyll Navigator dhe i
  printon ato.
- *Raporto ngecje pas*: sa sekonda mund të mos përgjigjet Navigator para se arsyeja të shkruhet në `errors.log`.
- *Aksesi root*: si mund të bëhet sërish si root një hap që iu refuzua leja: përmes `sudo`, përmes `pkexec`, ose
  asnjëherë.
- *Mbaj root të hapur*: sa minuta mbetet i hapur aksesi root pas përdorimit të fundit. Shihni
  [Puna si root](as-root.md).

## Nisja

![Kutia e cilësimeve në faqen Nisja: opsionet e nisjes dhe të mbylljes](shots/settings-startup.svg)

- *Ekzekuto menynë e përdoruesit*: menyja e përdoruesit (`F2`) hapet kur niset Navigator.
- *Pastro historikun*: hyrjet e historikut që nuk janë të gozhduara hiqen në çdo nisje.
- *Dil pas një ore pasiviteti*: Navigator mbyllet pas një ore pa asnjë tast ose klikim.
- *Ruaj desktopin vetë*: dritaret ruhen kur dilni dhe kthehen në nisjen e radhës.
- *Mbaj dosjen*: paneli aktiv e mban dosjen e vet pas një komande, si edhe në një desktop të rikthyer.

## Ndërfaqja

![Kutia e cilësimeve në faqen Ndërfaqja: opsionet e ekranit, madhësia e historikut dhe vonesa e këshillave, si edhe gjuha, ngjyrat, glifet, shenjat, drejtimi, skedat dhe shiriti i dritareve](shots/settings-interface.svg)

- *Ora*, *Fshih shiritin e menysë*, *Fshih rreshtin e gjendjes*: ora në shiritin e menysë, vetë shiriti i menysë deri
  te `F10`, dhe shiriti i tasteve në rreshtin e fundit.
- *ESC për ekranin e përdoruesit*: `Esc` në një rresht komandash të zbrazët shfaq konsolën deri në tastin e
  radhës.
- *Fshih rreshtin e komandave* dhe *Fshih automatikisht rreshtin e komandave*: e fsheh rreshtin e komandave
  gjithmonë, ose sa kohë është i zbrazët.
- *Kursor bllok*: një kursor në formë blloku te rreshti i komandave.
- *Vendi i redaktuesit* dhe *Vendi i shikuesit*: një skedar rihapet në dritaren dhe në vendin ku u la.
- *Historik redaktimi*, *Historik shikimi*, *Ndiq dosjet*: mbajnë listat që shfaqin `Alt+PgUp`, `Alt+PgDn` dhe
  `Alt+Backspace`.
- *Madh. historiku*: sa hyrje mban çdo listë historiku.
- *Vonesa ndihme (ms)*: sa kohë e mban miun para se të shfaqet një këshillë; 0 për aspak.
- *Gjuha*: gjuha e titujve dhe e mesazheve.
- *Ngjyrat*: sa ngjyra i dërgohen terminalit.
- *Glifet*: cilat shkronja supozohet se ka fonti i terminalit: ASCII e thjeshtë, Unicode, ose ikonat e një Nerd
  Font.
- *Zbeh prapa dialogëve*: ajo që është prapa një dialogu pikturohet e zbehtë.
- *Shenjat*: si vizatohen kutitë e zgjedhjes dhe butonat radio.
- *Drejtim teksti*: nga e majta në të djathtë, nga e djathta në të majtë, ose siç e lexon gjuha.
- *Skedat*: ku i shfaq kjo kuti skedat e saj.
- *Dritaret*: nëse dritaret e hapura renditen në shiritin e menysë, me numër ose me titujt e tyre.

## Konfirmimet

Çdo kuti e bën Navigator të pyesë para veprimit: fshirja e një skedari, fshirja e disa skedarëve, fshirja e një
dosjeje që nuk është e zbrazët, fshirja e skedarëve vetëm për lexim, krijimi i një dosjeje që e emërton një kopjim,
tërhiq-e-lësho, dalja, ruajtja në redaktues, fshirja e një faqerojtësi dhe mbyllja e një dritareje komandash që
komanda e saj ende po ekzekutohet.

## Mbrojtësit

![Kutia e cilësimeve në faqen Mbrojtësit: mbrojtësit e zgjedhur dhe të disponueshëm të ekranit, dhe koha para se të niset njëri](shots/settings-savers.svg)

Një mbrojtës ekrani merr ekranin pas njëfarë kohe pa asnjë tast ose klikim.

- *Të zgjedhurat* ndërrojnë me radhë. *Shto* e sjell një nga *Të disponueshmet*, dhe *Hiq* e heq.
- *Ora* është sa kohë pritet, ose *Kurrë*.
- *Përdor miun për ta thirrur*: lëvizja e treguesit në këndin e sipërm të djathtë e nis menjëherë një mbrojtës; sa
  kohë është në këndin e poshtëm të djathtë, nuk niset asnjë.

## Vendi

![Kutia e cilësimeve në faqen Vendi: formati i datës, ora, dita e parë e javës, kalendari dhe një shembull](shots/settings-country.svg)

- *Formati datës*: renditja në të cilën shkruhen datat, ose *I personalizuar* me formatin e shkruar te rreshti
  *Formati i vet*.
- *Ora*: ore me 12 ose me 24 orë.
- *Java fillon*: dita e parë e javës në kalendarë.
- *Lloji i kalendarit* dhe *Pamja e kalendarit*: cilin kalendar shfaq dritarja e kalendarit, dhe nëse qëndron pranë
  kalendarit gregorian.

*Shembull* shfaq një datë dhe një orë të shkruara siç u zgjodh.

## Redaktues/Shikues

![Kutia e cilësimeve në faqen Redaktues/Shikues: opsionet e redaktuesit, ato të shikuesit, kufijtë, madhësia e tab-it, ndarësi i rreshtave dhe kodimi rezervë](shots/settings-editor-viewer.svg)

Me çfarë nis një dritare e re redaktuesi ose shikuesi. Shumicën e opsioneve të redaktuesit mund t'i ndërroni për një
dritare nga menyja e saj *Opsione*.

Opsionet e redaktuesit:

- *Krijo kopje rezervë*: ruajtja me `F2` e mban skedarin e vjetër si `NAME.bak`.
- *Backspace heq dhëmbëzimin*: `Backspace` te hapësirat e para kthehet te dhëmbëzimi i një rreshti më sipër.
- *Kllapa automatike*: shkrimi i `(`, `{` ose `[` shkruan edhe çiftin e tij.
- *Dhëmbëzim automatik*: `Enter` e dhëmbëzon rreshtin e ri si atë më sipër.
- *Mbështjellje automatike* dhe *Justifiko kur mbështjell*: një rresht i shkruar përtej kufirit të djathtë
  mbështillet, dhe rreshti që mbetet pas zgjerohet deri te kufiri.
- *Blloqe vertikale*: blloqet shënohen si kolona.
- *Mbushje optimale*: hapësirat që arrijnë një ndalesë tab shkruhen si një tab.
- *Thekso rreshtin* dhe *Thekso kolonën*: theksohen rreshti dhe kolona e kursorit.
- *Blloqe të qëndrueshme*: blloku mbetet i shënuar kur lëviz kursori. *Mbishkruaj blloqet*, kur ai është
  çaktivizuar: shkrimi dhe ngjitja e zëvendësojnë bllokun.
- *Kyç skedarin*: redaktuesi mban një kyç mbi skedarin e vet që e shohin edhe programet e tjera.
- *Tasti Tab fut tabulime*: `Tab` fut një shenjë tab, jo hapësira.
- *Numrat e rreshtave*: rreshtat numërtohen në të majtë.
- *Serveri i gjuhës*: një redaktues i ri e hap tekstin e vet te [serveri i gjuhës](editor.md#serverët-e-gjuhës) që
  `lsp.ini` ia cakton. I çaktivizuar si parazgjedhje, sepse nis një program.
- *Shiriti i opsioneve*: korniza e poshtme shfaq opsionet e dritares, dhe një klik e ndërron njërin.

Opsionet e shikuesit: *Mënyra hex* i hap skedarët në hex, *Mbështill rreshtat* i mbështjell rreshtat e gjatë, dhe
*Shiriti i opsioneve* është si ai i redaktuesit.

- *Kufiri i majtë*, *Kufiri djathtas*, *Paragrafi*: kufijtë për [formatimin e paragrafëve](editor.md#kufijtë).
- *Madhësia e tab*: gjerësia e një tab-i.
- *Ndarësi (redaktues)*: fundi i rreshtit që merr një skedar i ri.
- *Kodimi rezervë*: si e lexon redaktuesi një skedar kur ai nuk është UTF-8.

## Llojet e shikuesit

![Kutia e cilësimeve në faqen Llojet e shikuesit: çdo lloj skedari që F3 e shfaq posaçërisht, me një kuti për ta ndezur dhe maskat e tij të skedarëve](shots/settings-viewer-types.svg)

Cilët skedarë i shfaq `F3` si diçka tjetër përveç tekstit të tyre: Markdown, reStructuredText dhe HTML si faqe, PDF
si teksti i vet, figurat si figura, CSV dhe TSV si tabelë, dhe skedarët e strukturuar (JSON, YAML, TOML, XML) si
pemë. Secili ka një kuti për ta ndezur dhe një rresht [maskash skedarësh](panels.md#maskat-e-skedarëve) që thotë mbi cilët
skedarë zbatohet. *Baza të dhënash SQLite* është maska për skedarët që hapen si bazë të dhënash.

## Panelet e skedarëve

![Kutia e cilësimeve në faqen Panelet e skedarëve: sjellja dhe opsionet e shfaqjes së paneleve, tasti i djathtë dhe mbajtja mend e cilësimeve të dosjeve](shots/settings-file-manager.svg)

Sjellja:

- *Ndrysho automatikisht dosjen*: paneli ndjek kursorin në pemën pranë tij.
- *Tërhiq-e-lësho nga kolonat*: skedarët mund të tërhiqen nga një panel me miun.
- *Bip pas kopjimit*: zilja e terminalit bie kur mbaron një kopjim.
- *ENTER hap arkivat*: `Enter` mbi një arkiv hyn brenda tij si në një dosje.
- *ENTER monton imazhet e diskut*: `Enter` mbi një skedar `.iso` ose `.img` e monton dhe e hap.
- *SPACE ndërron zgjedhjen*, *DEL fshin skedarët*, *BS - dosja e sipërme*: këto taste veprojnë mbi panelin sa kohë
  rreshti i komandave është i zbrazët.
- *Përdor tastet ←/→*: shigjetat, `Home` dhe `End` redaktojnë një rresht komandash që ka tekst. Kur është
  çaktivizuar, e bëjnë këtë me `Shift`.
- *Rifresko panelet vetë*: një panel e lexon sërish dosjen e vet kur ajo ndryshon në disk.
- *F8 çon në kosh*: `F8` i çon skedarët në Koshin në vend që t'i fshijë.
- *Skedarët e tjerë në desktop*: `Enter` mbi një skedar pa program të caktuar e hap në aplikacionin e desktopit.
- *Kthehu te vendi i fundit*: kur ktheheni në një dosje, kursori vihet aty ku u la.
- *Gjerësia kolonës Miller*: gjerësia e një kolone në pamjen Miller.

Shfaqja:

- *Titujt e kolonave*: një rresht titujsh mbi kolonat.
- *Ndarësi i informacionit*: një vijë mbi totalet nën listë.
- *Shenja e shënimit* dhe *Shenja*: një skedar i shënuar shënohet me një shenjë, dhe cilën shenjë.
- *Rreshti i objektivit të lidhjes*: një rresht nën panel tregon ku shpie një lidhje simbolike.
- *Flamujt e opsioneve*: korniza e poshtme shfaq opsionet e panelit, dhe një klik e ndërron njërin.
- *Gjendja e Git*: në një pemë pune të git, gjendja e çdo skedari, dhe dega në titull.

*Klik djathtas* zgjedh çfarë bën tasti i djathtë i miut në një panel: hap menynë e kontekstit, ose shënon
skedarët. *Mbaj mend cilësimet e dosjes* zgjedh cilat dosje mbajnë renditjen, pamjen, kolonat dhe maskën e vet të
skedarëve.

## Paneli i informacionit

![Kutia e cilësimeve në faqen Paneli i informacionit: rreshtat që shfaq paneli i informacionit, të gjithë të shënuar](shots/settings-drive-info.svg)

Cilët rreshta i shfaq paneli i informacionit (`Ctrl+L`): emri i dosjes, totalet e saj, skedari nën kursor, hollësitë
e medias, madhësia e vëllimit, hapësira e lirë dhe etiketa, kujtesa e makinës, dhe skedari i informacionit të dosjes.

## Parazgjedhjet e panelit

![Kutia e cilësimeve në faqen Parazgjedhjet e panelit: renditja, rreshtat nën listë, paneli i majtë dhe mënyra e panelit](shots/settings-panel-defaults.svg)

Si nisin panelet e një menaxheri të ri skedarësh.

- *Rendit sipas* dhe *Renditje e kundërt*: renditja në të cilën listohen skedarët.
- *Madhësia e dosjes*: madhësia e çdo dosjeje numërohet dhe shfaqet.
- *Skedari aktual*, *Skedarët e përzgjedhur*, *Totalet*, *Hapësira e lirë*: rreshtat nën listë.
- *Theksimi i skedarëve*: skedarët ngjyrosen sipas llojit.
- *Ekzekutuesit së pari* dhe *Arkivat së pari*: ata skedarë listohen para të tjerëve.
- *Paneli i majtë në menaxher të ri*: një panel skedarësh, paneli i informacionit, një pemë, ose asgjë.
- *Mënyra*: pamja e thjeshtë, e detajuar ose lista.

## Kolonat

![Kutia e cilësimeve në faqen Kolonat: kolonat për diskun, për një kërkim skedarësh dhe për një arkiv](shots/settings-column-defaults.svg)

Cilat kolona shfaq një panel në pamjen e detajuar, të vendosura veç për tri lloje listash. `Alt+K` i ndryshon për një
panel; shihni [Konfigurimi i kolonave](panels.md#cilësimi-i-kolonave).

- *Disku*: një dosje në disk ose në një server. Kolonat janë *Madhësia*, *Atributet*, *Lidhjet* (sa emra ka
  skedari), *Pronari* dhe *Data*.
- *Kërkimi*: lista me të cilën [Gjetja e skedarëve](panels.md#gjetja-e-skedarëve) e mbush një panel. Të njëjtat kolona.
- *Arkivat*: brenda një arkivi. *Madhësia origjinale*, *Madhësia e ngjeshur*, *Raporti* (sa u ngjesh),
  *Atributet*, *Pronari* dhe *Data*.

## Theksimi

![Kutia e cilësimeve në faqen Theksimi: maskat e skedarëve të pesë grupeve që panelet i ngjyrosin](shots/settings-highlight-groups.svg)

[Maskat e skedarëve](panels.md#maskat-e-skedarëve) të pesë grupeve që panelet i ngjyrosin: *Imazhet*, *Audio dhe video*,
*Dokumentet*, *Kodi burim* dhe *Të përkohshmit*. Një skedar që përputhet me maskën e një grupi listohet në ngjyrën e
atij grupi sa kohë *Theksimi i skedarëve* është i shënuar për panelin. Vetë ngjyrat janë të temës, dhe ndryshohen te
*Opsione > Ngjyrat* ([Ngjyrat](customizing.md#ngjyrat)).

Këto grupe ngjyrosin emrat në panele; ngjyrat që merr teksti brenda një skedari në shikues dhe në redaktues caktohen
në `highlight.ini` ([Theksimi i sintaksës](editor.md#ngjyrosja-e-sintaksës)).

## Komunikimet

![Kutia e cilësimeve në faqen Komunikimet: kohët e lidhjeve, skedarët e sjellë, integrimi me desktopin, opsionet e ssh dhe njoftimet](shots/settings-remote.svg)

- *Keep-alive çdo*: sa shpesh dërgohet një mesazh për ta mbajtur të hapur një lidhje me një server.
- *Lidhja pret*: sa pritet që një server të përgjigjet.
- *Mbyll pasivën pas*: sa kohë qëndron e hapur një lidhje e papërdorur.
- *Kërko ndryshime çdo*: sa shpesh kontrollohet dosja e një serveri për ndryshime.
- *Skedari i sjellë që ndryshoi një program kthehet*: nëse një skedar i tillë ngarkohet sërish: pasi të pyetet,
  gjithmonë, ose asnjëherë.
- *Integrimi me desktopin*: shërbimet e cilit desktop përdoren për vëllimet, lidhjet dhe hapjen e skedarëve.
- *Opsionet ssh të guaskës së largët*: fjalë që i shtohen komandës `ssh` të çdo guaske të largët.
- *Njofto kur mbaron një veprim i gjatë*: si i thuhet desktopit se një veprim i gjatë ka mbaruar ndërsa terminali
  ishte në sfond.

## Mjetet

![Kutia e cilësimeve në faqen Mjetet: skedarët e identitetit të age, dhe sa shpesh lexojnë lista e proceseve, shërbimet dhe monitori i sistemit](shots/settings-tools.svg)

- *Skedarët e identitetit age*: skedarët e çelësave me të cilët `age` dekripton.
- *Lista e proceseve çdo*, *Shërbimet çdo*, *Monitori i sistemit çdo*: sa shpesh rifreskohen ato dritare.
- *Menaxheri i shërbimeve*: me cilin menaxher shërbimesh flet dritarja Shërbimet.
- *Rreshtat e journal në F3*: sa nga ditari i një shërbimi hap `F3`.
