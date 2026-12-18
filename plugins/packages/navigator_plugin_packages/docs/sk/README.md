# Balíky

Zásuvný modul packages vám povie, z ktorého nainštalovaného balíka súbor pochádza, a umožní prezerať, čo každý balík
nainštaloval. Číta vlastnú databázu balíkov systému: databázu dpkg v Debiane a Ubuntu, pacmanu v Archu, rpm vo
Fedore a openSUSE.

## Stĺpec Balík

Okno *Nastavenie stĺpcov* (`Alt+K`) má pre podrobné zobrazenie stĺpec *Balík*, na začiatku vypnutý: balík, ktorý daný
súbor nainštaloval. Súbory, ktoré nenainštaloval žiadny balík, a adresáre, ktoré zdieľa niekoľko balíkov, nezobrazujú
nič. `Alt+B` (poradie triedenia) obsahuje *podľa balíka*.

Keď sa stĺpec zobrazí prvýkrát, databáza balíkov sa načíta na pozadí, čo v systéme s mnohými balíkmi trvá niekoľko
sekúnd; stĺpec sa vyplní, keď je hotovo. Znova sa načíta len po inštalácii alebo odstránení balíkov.

## Balík tohto súboru

*Balík tohto súboru* v kontextovej ponuke súboru (pod *Zásuvné moduly*) povie, ktorý balík ho nainštaloval, aj s jeho
verziou, a ponúkne vypísať všetky súbory toho balíka ako výsledky hľadania, aby ste ich mohli prezrieť alebo
skopírovať; `..` sa vráti do adresára.

V systéme, kde je `/bin` odkazom na `/usr/bin`, sa súbor nájde, nech jeho balík uviedol ktorúkoľvek z oboch ciest.

## Nainštalované balíky

`Nástroje > Pripojenie > Nainštalované balíky...` alebo adresa `pkg:///` otvorí panel so všetkými nainštalovanými
balíkmi a ich nainštalovanou veľkosťou. V balíku sú súbory, ktoré nainštaloval, v ich adresároch, tak ako sú teraz na
disku: `F3` jeden zobrazí a `F5` ho skopíruje von. Nič sa tam nedá zmeniť.

V tomto paneli *Prejsť na súbor na disku* v kontextovej ponuke (pod *Zásuvné moduly*) prenesie panel k súboru tam,
kde naozaj je.
