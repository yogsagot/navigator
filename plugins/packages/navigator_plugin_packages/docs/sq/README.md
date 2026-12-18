# Paketat

Shtojca packages ju tregon nga cila paketë e instaluar erdhi një skedar dhe ju lejon të shfletoni çfarë instaloi
secila paketë. Ajo lexon bazën e të dhënave të paketave të vetë sistemit: atë të dpkg në Debian dhe Ubuntu, të pacman
në Arch, të rpm në Fedora dhe openSUSE.

## Kolona Paketa

Kutia *Cilësimi i kolonave* (`Alt+K`) ka një kolonë *Paketa* për pamjen e detajuar, të fikur në fillim: paketa që
instaloi secilin skedar. Skedarët që nuk i instaloi asnjë paketë, dhe dosjet që i ndajnë disa paketa, nuk shfaqin asgjë.
`Alt+B` (renditja) ka *sipas paketës*.

Herën e parë që shfaqet kolona, baza e të dhënave të paketave lexohet në sfond, gjë që në një sistem me shumë paketa
zgjat disa sekonda; kolona mbushet kur mbaron. Ajo lexohet sërish vetëm pasi instalohen ose hiqen paketa.

## Paketa e këtij skedari

*Paketa e këtij skedari* në menynë e klikimit të djathtë të një skedari (nën *Shtojcat*) tregon cila paketë e
instaloi, me versionin e saj, dhe ofron të listojë të gjithë skedarët e asaj pakete si rezultate kërkimi, për t'i
shikuar ose kopjuar; `..` kthehet te dosja.

Në një sistem ku `/bin` është lidhje me `/usr/bin`, një skedar gjendet, cilëndo nga dy shtigjet të ketë shënuar paketa
e tij.

## Paketat e instaluara

`Mjetet > Lidhje > Paketat e instaluara...`, ose adresa `pkg:///`, hap një panel me çdo paketë të instaluar, me
madhësinë e saj të instaluar. Brenda një pakete janë skedarët që ajo instaloi, në dosjet e tyre, ashtu siç janë tani
në disk: `F3` shfaq një dhe `F5` e kopjon jashtë. Aty nuk mund të ndryshohet asgjë.

Në atë panel, *Shko te skedari në disk* në menynë e klikimit të djathtë (nën *Shtojcat*) e çon panelin te skedari aty
ku ndodhet në të vërtetë.
