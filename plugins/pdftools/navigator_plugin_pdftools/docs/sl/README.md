# Orodja PDF

Orodja PDF delajo z datotekami PDF, izbranimi na plošči: z označenimi ali s tisto pod kazalcem. Najdete jih v
`Orodja > Vtičniki > Orodja PDF`; *Zasukaj strani* in *Izvleci strani* sta tudi v kontekstnem meniju datoteke PDF
(pod *Vtičniki*).

Vsaka nova datoteka se shrani poleg izvirnika, v isto mapo, in obstoječa datoteka se nikoli ne prepiše: zasedeno ime
dobi številko, kot v `merged (2).pdf`. Edina izjema je *Zasukaj strani* z možnostjo *Nadomesti izvirnik*.
Datoteka se zapiše v celoti ali pa sploh ne, dolga operacija pa prikazuje svoj potek in jo je mogoče ustaviti.

## Združi

`Združi...` postavi strani izbranih PDF (dveh ali več) eno za drugo v novo datoteko. Okno jih navede v vrstnem redu,
v katerem si bodo sledile njihove strani: datoteko premaknete z gumboma *Gor* in *Dol*, novi datoteki pa date ime (na
začetku `merged.pdf`).

## Razdeli na strani

Vsaka stran vsakega izbranega PDF postane samostojna datoteka: iz `report.pdf` nastanejo `report-001.pdf`,
`report-002.pdf` in tako naprej.

## Izvleci strani

Vpraša, katere strani, nato jih v zapisanem vrstnem redu zapiše v novo datoteko, poimenovano po njih:
`report-p1-3,5.pdf`. Strani se zapišejo kot v pogovornem oknu za tiskanje: `1-3, 5, 8-` so strani od 1 do 3, stran 5
in strani od 8 do konca; `3,1` postavi stran 3 pred stran 1.

## Zasukaj strani

Vpraša, katere strani (na začetku vse) in v katero smer: 90 stopinj desno, 180 stopinj ali 90 stopinj levo. Rezultat
gre v `report-rotated.pdf` ali, z možnostjo *Nadomesti izvirnik*, kar čez samo datoteko.

## Šifriraj in dešifriraj

`Šifriraj...` dvakrat vpraša za geslo in zapiše `report-encrypted.pdf`, ki ob odpiranju zahteva to geslo. Uporabi
AES-256, kadar je nameščen paket Python `cryptography`; brez njega se uporabi šibkejši RC4, o čemer ste obveščeni.

`Dešifriraj...` vpraša za geslo izbranih šifriranih PDF in zapiše `report-decrypted.pdf` brez gesla.

PDF, ki zahteva geslo, ni mogoče združiti, razdeliti, iz njega izvleči strani ali ga zasukati: najprej ga dešifrirajte.
