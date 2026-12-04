# Porovnávanie

## Porovnanie adresárov

*Panel > Porovnať adresáre* porovná súbory oboch panelov podľa názvu.

![Dialógové okno Porovnať adresáre: čo porovnávať a čo robiť so súbormi, ktoré sa líšia](shots/compare-directories.svg)

- *Porovnať veľkosť*, *Porovnať čas*, *Porovnať atribúty* a *Porovnať obsah* určujú, čo spôsobí, že sa dva súbory
  s rovnakým názvom považujú za rovnaké. Iba *Porovnať obsah* súbory číta a trvá dlhšie.
- *Vybrať* označí v každom paneli súbory, ktoré nemajú zhodu v druhom. Skopírovaním označených súborov na druhú
  stranu sa druhý adresár zaktualizuje.
- *Zrušiť výber* namiesto toho odstráni označenie z týchto súborov.
- *Okno, rekurzívne* porovná adresáre so všetkým, čo obsahujú, a otvorí okno Synchronizácie.

## Synchronizácia

Okno Synchronizácie uvádza každý súbor, ktorý je iba na jednej strane alebo sa líši, pričom adresár ľavého panela
je vľavo. Každý riadok má akciu: kopírovať doprava, kopírovať doľava, odstrániť alebo preskočiť. Okno jednu
navrhne a ponuka *Synchronizovať* ju zmení pre riadok pod kurzorom alebo pre všetky riadky naraz.

![Okno Synchronizácie: tri súbory, ktoré sa líšia, každý so smerom, ktorým by sa kopíroval, a veľkosťami a dátumami na oboch stranách](shots/synchronize.svg)

- *Synchronizovať*, `F5`, vykoná akcie po opýtaní.
- *Porovnať súbory*, `Enter` alebo `F3`, ukáže dva súbory riadka vedľa seba.
- *Porovnať znova*, `Ctrl+R`, prečíta oba adresáre znova.
- *Zobraziť iba ľavé*, *Zobraziť iba pravé*, *Zobraziť rôzne* a *Zobraziť rovnaké* určujú, ktoré riadky sa uvedú.
- *Strom*, `Ctrl+T`, uvedie riadky ako strom adresárov.
- *Možnosti* určujú, ako sa súbory porovnávajú, a [masku súborov](panels.md#masky-súborov), ktorých súbory sa
  sledujú.

### Možnosti

*Možnosti* v okne Synchronizácie určujú, čo sa porovnáva a ako. *OK* porovná oba adresáre znova.

- *Maska* vyberá súbory, ktoré sa sledujú; prázdna porovná všetko. Vzory sa oddeľujú znakom `;`. Znak `-` pred
  vzorom vynechá jeho súbory a `/` za ním označuje adresáre: `*.py;-.git/`.
- *Časy sú rovnaké* určuje, ako blízko musia byť dva časy: *Presne, na sekundu*, *Do 2 sekúnd (FAT)* alebo *Do
  minúty (FTP)*.
- *Alebo presne hodinu od seba* berie za rovnaké aj časy vzdialené o jednu hodinu, čo spôsobuje zmena letného času
  na disku FAT.
- *Asymetricky: pravá sa stane kópiou ľavej* navrhne zmazať to, čo má iba pravá strana, a skopírovať doprava každý
  súbor, ktorý sa líši, bez ohľadu na to, ktorý je novší.

## Porovnanie súborov

*Súbor > Porovnať súbory* ukáže dva súbory vedľa seba s vyznačenými rozdielmi. Vezme dva označené súbory aktívneho
panela. Ak nie sú označené žiadne, vezme súbor pod kurzorom a súbor s rovnakým názvom v druhom paneli, alebo ak
taký nie je, súbor pod kurzorom druhého panela.

![Dve verzie súboru vedľa seba, zmenené a pridané riadky sú vyznačené](shots/compare-files.svg)
