# Porovnávání

## Porovnání adresářů

*Panel > Porovnat adresáře* porovná soubory obou panelů podle názvu.

![Dialogové okno Porovnat adresáře: co porovnat a co udělat se soubory, které se liší](shots/compare-directories.svg)

- *Porovnat velikost*, *Porovnat čas*, *Porovnat atributy* a *Porovnat obsah* volí, co způsobí, že se dva soubory
  stejného názvu počítají za stejné. Jen *Porovnat obsah* soubory čte a trvá déle.
- *Označit* označí v každém panelu soubory, které v druhém nemají protějšek. Zkopírováním označených souborů na
  druhou stranu se druhý adresář aktualizuje.
- *Zrušit označení* místo toho z těchto souborů označení odebere.
- *Rekurzivně v okně* porovná adresáře se vším, co obsahují, a otevře okno Synchronizovat.

## Synchronizace

Okno Synchronizovat vypisuje každý soubor, který je jen na jedné straně nebo se liší, s adresářem levého panelu
vlevo. Každý řádek má akci: kopírovat vpravo, kopírovat vlevo, odstranit nebo přeskočit. Okno jednu navrhne
a nabídka *Synchronizovat* ji změní pro řádek pod kurzorem nebo pro všechny řádky najednou.

![Okno Synchronizovat: tři soubory, které se liší, každý se směrem, kterým by se kopíroval, a velikosti a data na obou stranách](shots/synchronize.svg)

- *Synchronizovat*, `F5`, provede akce, nejprve se zeptá.
- *Porovnat soubory*, `Enter` nebo `F3`, zobrazí oba soubory řádku vedle sebe.
- *Porovnat znovu*, `Ctrl+R`, znovu načte oba adresáře.
- *Jen vlevo*, *Jen vpravo*, *Rozdílné* a *Zobrazit shodné* volí, které řádky se vypíšou.
- *Strom*, `Ctrl+T`, vypíše řádky jako strom adresářů.
- *Volby* nastaví, jak se soubory porovnávají, a [masku souborů](panels.md#masky-souborů) určující, které soubory se
  berou v úvahu.

### Volby

*Volby* v okně Synchronizovat nastavují, co se porovnává a jak. *OK* znovu porovná oba adresáře.

- *Maska soub.* volí soubory, které se berou v úvahu; prázdná porovná vše. Vzory se oddělují znakem `;`. Znak `-`
  před vzorem jeho soubory vynechá a znak `/` za ním označuje adresáře: `*.py;-.git/`.
- *Časy jsou shodné* říká, jak blízko u sebe musí dva časy být: *Přesně, na sekundu*, *Do 2 sekund (FAT)* nebo
  *Do minuty (FTP)*.
- *Nebo přesně hodinu od sebe* bere za stejné i časy vzdálené přesně jednu hodinu, což disku FAT způsobí změna
  letního času.
- *Asymetricky: pravá strana bude kopií levé* navrhne odstranit to, co má jen pravá strana, a zkopírovat vpravo
  každý soubor, který se liší, bez ohledu na to, který je novější.

## Porovnání souborů

*Soubor > Porovnat soubory* zobrazí dva soubory vedle sebe s vyznačenými rozdíly. Vezme dva označené soubory
aktivního panelu. Když není nic označeno, vezme soubor pod kurzorem a soubor stejného názvu v druhém panelu, nebo,
když tam soubor toho názvu není, soubor pod kurzorem druhého panelu.

![Dvě verze souboru vedle sebe se změněnými a přidanými řádky vyznačenými](shots/compare-files.svg)
