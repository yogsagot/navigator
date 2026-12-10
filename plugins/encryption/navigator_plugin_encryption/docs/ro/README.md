# Criptare

*Fișier > Codificare > Criptare* criptează și decriptează fișiere cu GnuPG (`gpg`) sau `age`. Un program care nu
este instalat apare estompat.

![Caseta Criptare fișiere: programul, o frază de acces sau cheile destinatarilor și două opțiuni](shots/encryption.svg)

*Criptare* lucrează asupra fișierelor marcate și a tot ce se află într-un director marcat. Fiecare fișier este scris
lângă el însuși ca `NAME.gpg` sau `NAME.age`.

- *Program* este *GnuPG (gpg)* sau *age*.
- *Criptare pentru* o *Frază de acces*, tastată de două ori, sau pentru *Chei ale destinatarilor*. Destinatarii
  sunt separați prin spații: ID-uri de chei sau amprente pentru gpg, chei sau fișiere de chei pentru age. *Chei*
  alege dintre cheile lui gpg.
- *ASCII armor* scrie fișierele criptate ca text; gpg le numește `NAME.asc`.
- *Ștergere originale* elimină fiecare fișier după ce copia lui criptată a fost scrisă.

*Decriptare* lucrează asupra fișierelor criptate marcate, sau a celui de sub cursor, și scrie fiecare înapoi lângă el
însuși, sub numele lui fără terminație. O frază de acces este cerută doar când un fișier are nevoie de ea, și o
singură dată pentru toate.
