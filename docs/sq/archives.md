# Arkivat

Navigator e shfaq një arkiv si dosje: `Enter` mbi një skedar zip ose tar hyn brenda tij, dhe skedarët në të mund të
shihen e të kopjohen jashtë si çdo tjetër. Kjo faqe flet për hapjen, krijimin dhe shpaketimin e arkivave.

## Hap një arkiv

![Një skedar zip i hapur në një panel në pamjen e detajuar: dosjet dhe skedarët e tij me madhësinë, madhësinë e paketuar, raportin dhe datën, dhe madhësinë e paketuar e raportin e skedarit nën kursor](shots/open-archive.svg)

`Enter` ose `Ctrl+PgDn` mbi një arkiv hyn brenda tij; `..` në majë të tij të nxjerr jashtë. `Enter` e njeh një arkiv
nga emri: `.zip`, `.tar.gz`, `.7z`, `.deb` e të ngjashme. *Skedari > Arkivi > Hap arkivin*, ose `Ctrl+PgDn`, e hap
skedarin nën kursor si arkiv cilido qoftë emri i tij, gjë që shërben për të parë brenda një biblioteke statike
(`.a`) ose një AppImage, që `Enter` do ta ekzekutonte. Kur *ENTER hap arkivat* është çaktivizuar në faqen [Panelet e
skedarëve](settings.md#panelet-e-skedarëve) të cilësimeve, e bën vetëm `Ctrl+PgDn`.

Brenda, `F5` kopjon skedarë jashtë. Aty ku formati mund të ndryshohet, `F8` fshin skedarë dhe skedarët mund të
kopjohen edhe brenda. Pamja e detajuar shfaq për çdo skedar madhësinë e paketuar dhe sa është paketuar.

| Formati | Çfarë kërkon | Mund të ndryshohet |
|---|---|---|
| ZIP, TAR, dhe TAR i paketuar me gzip, bzip2 ose xz | Asgjë | Po |
| Një skedar i vetëm i paketuar me gzip, bzip2, xz ose lzma | Asgjë | Vetëm ai skedar |
| TAR ose një skedar i vetëm i paketuar me zstd | Programi `zstd`, para Python 3.14 | Po; për një skedar të vetëm, vetëm ai skedar |
| 7Z | 7-Zip (`7z`, `7zz` ose `7za`) | Po |
| RAR | `unrar`, ose `7z` ose `7zz` i 7-Zip | Vetëm me `rar` të RARLAB |
| Paketat Debian dhe RPM, CPIO, bibliotekat statike (`.a`) | Asgjë | Jo |
| Imazhet SquashFS dhe AppImage | `unsquashfs`, nga squashfs-tools | Jo |

Kur mungon një program, `Enter` thotë cilin të instaloni në vend që të ekzekutojë skedarin. Një arkiv me fjalëkalim
e kërkon atë.

## Testo një arkiv

*Skedari > Arkivi > Testo arkivin*, brenda një arkivi, i lexon skedarët e zgjedhur nga fillimi në fund dhe kontrollon
secilin, ose gjithë arkivin kur kursori është mbi `..` dhe asgjë nuk është shënuar. Një skedar që dështon në kontroll
emërtohet. *Vetëm testo* në kutinë [Nxirr](#nxirr-skedarët) bën të njëjtën nga jashtë.

## Krijo një arkiv

`Shift+F1`, ose *Skedari > Arkivi > Krijo arkiv*, paketon të zgjedhurit në një arkiv të ri.

![Kutia Krijo arkiv: emri i arkivit, lloji i tij, ngjeshja dhe tre opsione](shots/create-archive.svg)

- *Arkivo në* është emri i arkivit. Rreshti hapet me dosjen e panelit tjetër; një emër pa dosje e krijon arkivin në
  dosjen aktuale. *Pema* e zgjedh dosjen nga një pemë. Nëse arkivi ekziston tashmë, pyeteni nëse do të shtoni në të
  ose do ta zëvendësoni.
- *Lloji i arkivit* zgjedh formatin. Mbarimi i emrit ndjek llojin, dhe shkrimi i një mbarimi zgjedh llojin. Një lloj
  që kërkon një program që nuk e keni të instaluar është gri, dhe rreshti mbi butonat thotë cilin.
- *Ngjeshja* këmbën kohën me madhësinë, nga *Asnjë* te *Ultra*. Nivelet që një format nuk i ka janë gri; një TAR i
  thjeshtë nuk ka asnjë.
- *Fjalëkalimi* e enkripton arkivin. Ofrohet për ZIP dhe 7Z kur 7-Zip është i instaluar, dhe për RAR. Ju kërkohet ta
  shkruani edhe një herë.

Opsionet:

- *Ruaj shtigjet* mban dosjet e çdo skedari brenda arkivit, jo vetëm emrin e tij.
- *Zhvendos skedarët* i fshin skedarët sapo të jenë në arkiv.
- *Ndiq lidhjet* paketon atë që tregon një lidhje, jo vetë lidhjen.

## Nxirr skedarët

![Kutia Nxirr skedarët: ku të nxirret, Nxirr me shtigje e shënuar, Vetëm testo, dhe butonat OK, Anulo, Pema dhe Ndihmë](shots/extract.svg)

`Shift+F2` mbi një arkiv, ose *Skedari > Arkivi > Nxirr arkivin*, e shpaketon në dosjen që emërtoni. Brenda një
arkivi, *Nxirr në* shpaketon të zgjedhurit.

- *Nxirr me shtigje* krijon dosjet e arkivit. Pa të, çdo skedar shkon drejt në dosjen e synuar.
- *Vetëm testo* kontrollon arkivin për gabime dhe nuk shkruan asgjë.

*Pema* e zgjedh dosjen e synuar nga një pemë.
