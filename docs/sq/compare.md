# Krahasimi

## Krahaso dosjet

*Paneli > Krahaso dosjet* krahason skedarët e dy paneleve sipas emrit.

![Kutia Krahaso dosjet: çfarë të krahasohet dhe çfarë të bëhet me skedarët që ndryshojnë](shots/compare-directories.svg)

- *Krahaso madhësinë*, *Krahaso kohën*, *Krahaso atributet* dhe *Krahaso përmbajtjen* zgjedhin se çfarë i bën dy
  skedarë me të njëjtin emër të llogariten si të njëjtë. Vetëm *Krahaso përmbajtjen* i lexon skedarët dhe zgjat
  më shumë.
- *Përzgjidh* shënon, në secilin panel, skedarët që nuk kanë përputhje në tjetrin. Kopjimi i skedarëve të shënuar
  nga njëri panel në tjetrin e sjell dosjen tjetër në të njëjtën gjendje.
- *Hiq zgjedhjen* i heq shënimet nga ato skedarë.
- *Dritare, rekursive* i krahason dosjet me gjithçka brenda tyre dhe hap dritaren Sinkronizo.

## Sinkronizo

Dritarja Sinkronizo liston çdo skedar që është vetëm në një anë ose që ndryshon, me dosjen e panelit të majtë në të
majtë. Çdo rresht ka një veprim: kopjo djathtas, kopjo majtas, fshi ose kapërce. Dritarja propozon një, dhe menyja
*Sinkronizo* e ndryshon për rreshtin nën kursor ose për të gjithë rreshtat njëherësh.

![Dritarja Sinkronizo: tre skedarë që ndryshojnë, secili me drejtimin në të cilin do të kopjohet, dhe madhësitë e datat në të dyja anët](shots/synchronize.svg)

- *Sinkronizo*, `F5`, kryen veprimet, duke pyetur më parë.
- *Krahaso skedarët*, `Enter` ose `F3`, shfaq dy skedarët e rreshtit krah për krah.
- *Krahaso sërish*, `Ctrl+R`, i lexon sërish të dyja dosjet.
- *Shfaq vetëm majtas*, *Shfaq vetëm djathtas*, *Shfaq të ndryshmit* dhe *Shfaq të njëjtët* zgjedhin cilët rreshta
  listohen.
- *Pamje peme*, `Ctrl+T`, i liston rreshtat si një pemë dosjesh.
- *Opsione* cakton mënyrën e krahasimit të skedarëve dhe një [maskë skedarësh](panels.md#maskat-e-skedarëve) që thotë cilët
  skedarë shqyrtohen.

### Opsionet

*Opsione* në dritaren Sinkronizo cakton çfarë krahasohet dhe si. *OK* i krahason sërish të dyja dosjet.

- *Maska* zgjedh skedarët që shqyrtohen; bosh krahason gjithçka. Modelet ndahen me `;`. Një `-` para një modeli i
  lë jashtë skedarët e tij, dhe një `/` pas tij emërton dosje: `*.py;-.git/`.
- *Kohët janë të njëjta* thotë sa afër duhet të jenë dy kohë: *Saktësisht, deri në sekondë*, *Brenda 2 sekondave
  (FAT)* ose *Brenda një minute (FTP)*.
- *Ose saktësisht një orë larg* i merr si të njëjta edhe kohët që dallojnë saktësisht një orë, gjë që ndryshimi
  i orës verore i bën një disku FAT.
- *Asimetrik: e djathta kopjon të majtën* propozon fshirjen e asaj që e ka vetëm ana e djathtë dhe kopjimin
  djathtas të çdo skedari që ndryshon, cilido qoftë më i ri.

## Krahaso skedarët

*Skedari > Krahaso skedarët* shfaq dy skedarë krah për krah me dallimet e shënuara. Ai merr dy skedarët e shënuar
të panelit aktiv. Nëse nuk është shënuar asnjë, merr skedarin nën kursor dhe skedarin me të njëjtin emër në panelin
tjetër, ose, kur nuk ka të tillë, skedarin nën kursorin e panelit tjetër.

![Dy versione të një skedari krah për krah, me rreshtat e ndryshuar dhe të shtuar të shënuar](shots/compare-files.svg)
