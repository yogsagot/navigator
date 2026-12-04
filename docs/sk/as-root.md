# Práca ako root

Keď je krok na vašom disku odmietnutý, pretože vám chýba oprávnenie, Navigator ho môže vykonať znova ako root.
Opýta sa na vaše heslo cez `sudo`, alebo nechá pýtať `pkexec`. Heslo sa neuchováva, ale prístup root zostane
otvorený niekoľko minút po svojom poslednom kroku a zavrie sa, keď Navigator skončí.

## Otázka Ako root

Keď je odmietnuté kopírovanie, presun, zmazanie, premenovanie, vytvorenie adresára alebo odkazu, zmena atribútov,
uloženie v editore alebo čítanie súboru, správa ponúkne *Ako root*: vedľa *Preskočiť* a *Zrušiť*, keď zostáva viac
súborov na pokračovanie, ako pri kopírovaní alebo mazaní, a inak iba vedľa *Zrušiť*. Zvoľte ho, zadajte heslo a krok
sa vykoná znova ako root -- rovnako ako každý ďalší krok tej istej operácie, bez ďalšieho pýtania.

Vstup do adresára, ktorý nesmiete čítať, kladie rovnakú otázku. Po odpovedi panel vypíše adresár ako root: jeho
cesta sa zobrazí ako `root:///path` a kopírovanie, mazanie, prezeranie, úpravy a ostatné tam fungujú ako všade
inde. Príkazy, ktoré by bežali ako vy, a nie ako root, napríklad *Do panela* a *Zobraziť pevné odkazy*, sú tam
zosivené. Pri návrate hore do adresára, ktorý smiete čítať, sa panel vráti na disk.

## Prístup root

*Nástroje > Získať prístup root* sa raz opýta na heslo a ponechá prístup root otvorený: kým sa nezavrie, adresár,
ktorý nesmiete čítať, sa otvorí ako root bez pýtania a [konzola](console.md) spustí shell root, ktorý sleduje
panel. Kým je otvorený, na lište ponúk vedľa hodín sa zobrazuje *ROOT*, a na lište klávesov, keď je lišta ponúk
skrytá alebo je zobrazená konzola.

*Nástroje > Zavrieť prístup root* -- tá istá položka, premenovaná počas otvoreného prístupu root -- alebo kliknutie
na *ROOT* ho zavrie: panely, ktoré prehliadali ako root, sa vrátia na disk a konzola sa vráti k vášmu vlastnému
shellu.

Prístup root sa tiež zavrie sám, keď sa istý čas nepoužíval, a vždy, keď Navigator skončí.

## Nastavenia

Na stránke [Systém](settings.md#systém) v nastaveniach:

- *Prístup root* určuje, ako sa stať rootom: *Auto* použije `sudo`, inak `pkexec`; *sudo* a *pkexec* použijú ten
  jeden; *Nikdy neponúkať* to vypne. Pri *Nikdy neponúkať*, alebo keď nie je nainštalovaný ani jeden program,
  nič neponúka *Ako root*.
- *Držať root otvorený* je počet minút, počas ktorých prístup root zostane otvorený po svojom poslednom kroku. Pri
  `0` sa zavrie hneď po skončení každej operácie.

Ak už Navigator beží ako root, nič sa neponúka: každý krok je krokom rootu.
