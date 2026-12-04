# Archívy

Navigator zobrazuje archív ako adresár: `Enter` na súbore zip alebo tar vojde dovnútra a súbory v ňom možno
prezerať a kopírovať von ako akékoľvek iné. Táto stránka je o otváraní, vytváraní a rozbaľovaní archívov.

## Otvorenie archívu

![Súbor zip otvorený v paneli v podrobnom zobrazení: jeho adresáre a súbory s veľkosťou, zbalenou veľkosťou, pomerom a dátumom a zbalená veľkosť a pomer súboru pod kurzorom](shots/open-archive.svg)

`Enter` alebo `Ctrl+PgDn` na archíve vojde dovnútra; `..` na jeho vrchu vráti späť von. `Enter` pozná archív podľa
jeho názvu: `.zip`, `.tar.gz`, `.7z`, `.deb` a podobne. *Súbor > Archív > Otvoriť archív* alebo `Ctrl+PgDn` otvorí
súbor pod kurzorom ako archív bez ohľadu na jeho názov, čo je spôsob, ako nazrieť do statickej knižnice (`.a`) alebo
do AppImage, ktorý by `Enter` spustil. Ak je na stránke [Panely súborov](settings.md#panely-súborov) v nastaveniach
nezaškrtnuté *ENTER otvorí archív*, robí to iba `Ctrl+PgDn`.

Vnútri `F5` kopíruje súbory von. Tam, kde sa formát dá meniť, `F8` maže súbory a možno do nich aj kopírovať.
Podrobné zobrazenie ukazuje zbalenú veľkosť každého súboru a to, o koľko sa zbalil.

| Formát | Čo potrebuje | Dá sa meniť |
|---|---|---|
| ZIP, TAR a TAR zbalený pomocou gzip, bzip2 alebo xz | Nič | Áno |
| Jeden súbor zbalený pomocou gzip, bzip2, xz alebo lzma | Nič | Iba ten jeden súbor |
| TAR alebo jeden súbor zbalený pomocou zstd | Program `zstd`, pred Pythonom 3.14 | Áno; pri jednom súbore iba ten súbor |
| 7Z | 7-Zip (`7z`, `7zz` alebo `7za`) | Áno |
| RAR | `unrar` alebo `7z` či `7zz` z 7-Zip | Iba s `rar` od RARLAB |
| Balíky Debian a RPM, CPIO, statické knižnice (`.a`) | Nič | Nie |
| Obrazy SquashFS a AppImage | `unsquashfs` zo squashfs-tools | Nie |

Keď program chýba, `Enter` povie, ktorý nainštalovať, namiesto spustenia súboru. Archív s heslom sa na heslo
opýta.

## Otestovanie archívu

*Súbor > Archív > Otestovať archív* vnútri archívu prečíta vybrané súbory a skontroluje každý z nich, alebo celý
archív, keď je kurzor na `..` a nič nie je označené. Súbor, ktorý kontrolou neprejde, sa uvedie podľa názvu. *Iba
testovať* v dialógovom okne [Rozbaliť](#rozbalenie-súborov) robí to isté zvonku.

## Vytvorenie archívu

`Shift+F1` alebo *Súbor > Archív > Vytvoriť archív* zbalí výber do nového archívu.

![Dialógové okno Vytvoriť archív: názov archívu, jeho typ, kompresia a tri voľby](shots/create-archive.svg)

- *Archívovať do* je názov archívu. Riadok sa otvorí s adresárom druhého panela; názov bez adresára vytvorí archív
  v aktuálnom. *Strom* vyberie adresár zo stromu. Ak archív už existuje, program sa opýta, či doňho pridať, alebo
  ho nahradiť.
- *Typ archívu* vyberá formát. Koncovka názvu sleduje typ a napísaním koncovky sa typ zvolí. Typ, ktorý potrebuje
  program, čo nemáte nainštalovaný, je zosivený a riadok nad tlačidlami povie, ktorý.
- *Kompresia* vymieňa čas za veľkosť, od *Žiadna* po *Ultra*. Úrovne, ktoré formát nemá, sú zosivené; obyčajný TAR
  žiadne nemá.
- *Heslo* archív zašifruje. Dostupné je pre ZIP a 7Z, keď je nainštalovaný 7-Zip, a pre RAR. Program sa opýta na
  jeho druhé zadanie.

Voľby:

- *Ukladať cesty* ponechá v archíve adresáre každého súboru, nielen jeho názov.
- *Presunúť súbory* zmaže súbory po ich vložení do archívu.
- *Nasledovať odkazy* zbalí to, na čo odkaz ukazuje, nie samotný odkaz.

## Rozbalenie súborov

![Dialógové okno Rozbaliť súbory: kam rozbaliť, zaškrtnuté Rozbaliť s cestami, Iba testovať a tlačidlá OK, Zrušiť, Strom a Pomoc](shots/extract.svg)

`Shift+F2` na archíve alebo *Súbor > Archív > Rozbaliť archív* ho rozbalí do adresára, ktorý určíte. Vnútri archívu
*Rozbaliť do* rozbalí výber.

- *Rozbaliť s cestami* vytvorí adresáre archívu. Bez neho ide každý súbor priamo do cieľového adresára.
- *Iba testovať* skontroluje archív na chyby a nič nezapíše.

*Strom* vyberie cieľový adresár zo stromu.
