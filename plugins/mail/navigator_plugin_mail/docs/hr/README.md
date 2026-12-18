# Pošta

Dodatak mail otvara datoteke pošte onako kako Navigator otvara zip: `Enter` na `.eml` (jedna poruka) ili `.mbox`
(poštanski sandučić s mnogo poruka) ulazi u njega. Ono što je unutra pregledajte s `F3`, a privitke kopirajte na
drugu ploču s `F5`. Unutra se ništa ne može mijenjati.

## Što je unutra

`.mbox` sadrži po jednu mapu za svaku poruku, numerirane redom kojim su u datoteci, s datumom i predmetom:
`12 2026-12-01 Račun za studeni`. `.eml` sadrži iste datoteke izravno.

| Datoteka | Što je to |
|---|---|
| `message.txt` | Od koga je i kome, datum i predmet, zatim tekst poruke |
| `message.html` | HTML inačica poruke, ako je ima (`F3` je prikazuje složenu) |
| `message.eml` | Poruka onakva kakva je u datoteci, sa svim zaglavljima |
| Svaki privitak | Pod vlastitim nazivom. Dva privitka istog naziva numeriraju se (`data (2).csv`); privitak bez naziva zove se `attachment-N` |
| Proslijeđena poruka | Kao `Subject.eml`, u koju `Enter` također ulazi |

## Ostale datoteke pošte

Datoteka pošte bez jednog od tih nastavaka – Thunderbirdov `Inbox`, pojedinačna datoteka iz Maildira – otvara se s
`Ctrl+PgDn` (`Datoteka > Arhiva > Otvori arhivu`) na njoj.

Veliki sandučić čita se jednom, kad se otvori, uz okvir koji `Esc` zaustavlja.

## Postavke

`[plugin_mail] enter_opens_mail` u `navigator.ini` (isprva uključeno): kad je isključeno, `Enter` na `.eml` ili
`.mbox` otvara ga kao svaku drugu datoteku, u vašem programu za poštu; `Ctrl+PgDn` i dalje ulazi u njega. Promjena
vrijedi od sljedećeg pokretanja.
