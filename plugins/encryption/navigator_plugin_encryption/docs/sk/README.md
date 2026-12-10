# Šifrovanie

*Súbor > Kódovanie > Šifrovanie* šifruje a dešifruje súbory pomocou GnuPG (`gpg`) alebo `age`. Program, ktorý nie
je nainštalovaný, je zosivený.

![Dialógové okno Šifrovať súbory: program, heslová fráza alebo kľúče príjemcov a dve voľby](shots/encryption.svg)

*Šifrovať* pracuje s označenými súbormi a všetkým vnútri označeného adresára. Každý súbor sa zapíše vedľa seba ako
`NAME.gpg` alebo `NAME.age`.

- *Program* je *GnuPG (gpg)* alebo *age*.
- *Šifrovať pre* *Heslová fráza*, zadaná dvakrát, alebo *Kľúče príjemcov*. Príjemcovia sa oddeľujú medzerami:
  ID kľúčov alebo odtlačky pre gpg, kľúče alebo súbory kľúčov pre age. *Kľúče...* vyberie z kľúčov gpg.
- *ASCII armor* zapíše šifrované súbory ako text; gpg ich pomenuje `NAME.asc`.
- *Odstrániť originály* odstráni každý súbor po zapísaní jeho šifrovanej kópie.

*Dešifrovať* pracuje s označenými šifrovanými súbormi alebo so súborom pod kurzorom a zapíše každý späť vedľa seba
pod názvom bez koncovky. Heslová fráza sa pýta iba vtedy, keď ju súbor potrebuje, a raz pre všetky.
