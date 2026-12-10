# Šifriranje

*Datoteka > Kodiranje > Šifriranje* šifrira in dešifrira datoteke z GnuPG (`gpg`) ali `age`. Program, ki ni nameščen,
je obarvan sivo.

![Pogovorno okno Šifriraj datoteke: program, geslo ali ključi prejemnikov in dve možnosti](shots/encryption.svg)

*Šifriraj* deluje na označenih datotekah in vsem znotraj označene mape. Vsaka datoteka se zapiše ob sebi kot
`IME.gpg` ali `IME.age`.

- *Program* je *GnuPG (gpg)* ali *age*.
- *Šifriraj za* *Geslo*, vpisano dvakrat, ali za *Ključi prejemnikov*. Prejemniki so ločeni s presledki: ID-ji ključev
  ali prstni odtisi za gpg, ključi ali datoteke ključev za age. *Ključi* izbere med ključi programa gpg.
- *ASCII armor* zapiše šifrirane datoteke kot besedilo; gpg jih poimenuje `IME.asc`.
- *Izbriši izvirnike* odstrani vsako datoteko, ko je njena šifrirana kopija zapisana.

*Dešifriraj* deluje na označenih šifriranih datotekah ali tisti pod kazalcem in vsako zapiše nazaj ob sebi pod
imenom brez končnice. Geslo se vpraša samo, kadar ga datoteka potrebuje, in enkrat za vse.
