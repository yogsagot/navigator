# Dulkóðun

*Skrá > Kóðun > Dulkóðun* dulkóðar og afkóðar skrár með GnuPG (`gpg`) eða `age`. Forrit sem er ekki uppsett er
grátt.

![Gluggi til að dulkóða skrár: forritið, lykilfrasi eða lyklar viðtakenda og tveir valkostir](shots/encryption.svg)

*Dulkóða* verkar á merktu skrárnar, og allt sem er innan í merktri möppu. Hver skrá er skrifuð við hlið sjálfrar
sín sem `NAME.gpg` eða `NAME.age`.

- *Forrit* er *GnuPG (gpg)* eða *age*.
- *Dulkóða fyrir* *Lykilfrasi*, sleginn inn tvisvar, eða *Lyklar viðtakenda*. Viðtakendur eru aðskildir með
  bilum: lykilauðkenni eða fingraför fyrir gpg, lyklar eða skrár með lyklum fyrir age. *Lyklar...* velur úr
  lyklum gpg.
- *ASCII-brynja* skrifar dulkóðuðu skrárnar sem texta; gpg nefnir þær `NAME.asc`.
- *Eyða frumritum* fjarlægir hverja skrá þegar dulkóðaða afritið hennar hefur verið skrifað.

*Afkóða* verkar á merktu dulkóðuðu skrárnar, eða þá sem er undir bendlinum, og skrifar hverja aftur við hlið
sjálfrar sín undir nafni sínu án endingarinnar. Beðið er um lykilfrasa aðeins þegar skrá þarfnast hans, og einu
sinni fyrir þær allar.
