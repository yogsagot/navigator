# Štítky

Zásuvný modul štítkov vám umožňuje priraďovať súborom a adresárom štítky s vlastnými slovami („práca“, „faktúry“,
„na prečítanie“) a podľa štítku ich potom znova nájsť. Sú to tie isté štítky, aké používa Dolphin z KDE: uchovávajú
sa pri každom súbore v jeho rozšírenom atribúte `user.xdg.tags`, takže štítok priradený v Navigatore sa zobrazí
v Dolphine a naopak, a putujú so súborom, keď sa kopíruje alebo presúva na disk rovnakého druhu.

## Zobrazenie štítkov

- Za názvom súboru so štítkami je na paneloch `•`.
- Okno *Nastavenie stĺpcov* (`Alt+K`) má pre podrobné zobrazenie stĺpec *Štítky*, na začiatku vypnutý, ktorý uvádza
  štítky každého súboru.
- `Alt+B` (poradie triedenia) obsahuje *podľa štítkov*: najprv súbory so štítkami, zoskupené podľa ich štítkov,
  súbory bez štítkov nakoniec.

## Priraďovanie štítkov

Vyberte súbory (alebo dajte kurzor na jeden z nich) a zvoľte `Nástroje > Zásuvné moduly > Štítky > Oštítkovať...`
alebo *Štítky...* v kontextovej ponuke panela (pod *Zásuvné moduly*). Okno ukazuje štítky, ktoré majú všetky súbory
spoločné, oddelené čiarkami. Zmeňte ich a stlačte `Enter`:

- štítok, ktorý pridáte, sa pridá každému vybranému súboru;
- štítok, ktorý odstránite, sa odoberie každému vybranému súboru;
- ostatné štítky každého súboru zostanú nedotknuté.

Vymazaním riadka sa spoločné štítky odoberú. Štítok nemôže obsahovať čiarku.

Štítky sa zapisujú tak ako atribúty súborov (`Alt+E`), takže zásuvný modul, ktorý stráži vaše súbory, to môže
odmietnuť, a tam, kde nemáte oprávnenie, sa ponúkne *Ako root*. `Súbor > Späť` (`Ctrl+Z`) vráti štítky do pôvodného
stavu.

## Hľadanie podľa štítku

`Nástroje > Zásuvné moduly > Štítky > Hľadať podľa štítku...` sa opýta na štítok a vypíše každý súbor a adresár
v adresári panela a pod ním, ktorý ho má, bez ohľadu na veľkosť písmen (`Red` nájde `red`). Zoznam je výpis
nájdených súborov: so súbormi pracujte ako na ktoromkoľvek paneli a `..` vás vráti späť.

## Kde štítky fungujú

Len pri súboroch na disku tohto počítača a len tam, kde súborový systém uchováva rozšírené atribúty. Bežné súborové
systémy Linuxu áno (ext4, Btrfs, XFS a tmpfs na novších jadrách); jednotky FAT a exFAT nie a niektoré sieťové
zdieľania tiež nie. Súbor tam jednoducho nemá žiadne štítky. Archívy a vzdialené panely ich tiež nemajú.
