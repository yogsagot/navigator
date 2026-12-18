# Nástroje PDF

Nástroje PDF pracujú so súbormi PDF vybranými v paneli: s označenými, alebo s tým pod kurzorom. Nájdete ich v
`Nástroje > Zásuvné moduly > Nástroje PDF`; *Otočiť strany* a *Vybrať strany* sú aj v kontextovej ponuke súboru PDF
(pod *Zásuvné moduly*).

Každý nový súbor sa uloží vedľa originálu, do toho istého adresára, a existujúci súbor sa nikdy neprepíše: obsadený
názov dostane číslo, ako v `merged (2).pdf`. Jedinou výnimkou je *Otočiť strany* s voľbou *Nahradiť originál*.
Súbor sa zapíše celý, alebo vôbec, a dlhá operácia ukazuje svoj priebeh a dá sa zastaviť.

## Zlúčiť

`Zlúčiť...` uloží strany vybraných PDF (dvoch alebo viacerých) jednu za druhou do nového súboru. Okno ich vypíše v
poradí, v akom budú nasledovať ich strany: súbor presuniete tlačidlami *Nahor* a *Nadol*, a novému súboru dáte názov
(na začiatku `merged.pdf`).

## Rozdeliť na strany

Každá strana každého vybraného PDF sa stane samostatným súborom: z `report.pdf` vzniknú `report-001.pdf`,
`report-002.pdf` a tak ďalej.

## Vybrať strany

Opýta sa, ktoré strany, a potom ich zapíše v zadanom poradí do nového súboru pomenovaného podľa nich:
`report-p1-3,5.pdf`. Strany sa zadávajú ako v dialógu tlače: `1-3, 5, 8-` sú strany 1 až 3, strana 5 a strany od 8
po koniec; `3,1` dá stranu 3 pred stranu 1.

## Otočiť strany

Opýta sa, ktoré strany (na začiatku všetky) a ktorým smerom: 90 stupňov doprava, 180 stupňov, alebo 90 stupňov doľava.
Výsledok sa uloží do `report-rotated.pdf`, alebo s voľbou *Nahradiť originál* priamo cez samotný súbor.

## Zašifrovať a dešifrovať

`Zašifrovať...` sa dvakrát opýta na heslo a zapíše `report-encrypted.pdf`, ktorý si pri otvorení toto heslo vypýta.
Použije AES-256, ak je nainštalovaný balík Pythonu `cryptography`; bez neho sa použije slabší RC4 a budete na to
upozornení.

`Dešifrovať...` sa opýta na heslo vybraných zašifrovaných PDF a zapíše `report-decrypted.pdf` bez hesla.

PDF, ktoré vyžaduje heslo, sa nedá zlúčiť, rozdeliť, nedajú sa z neho vybrať strany ani ho otočiť: najprv ho
dešifrujte.
