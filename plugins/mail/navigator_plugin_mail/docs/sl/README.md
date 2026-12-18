# Pošta

Vtičnik mail odpira poštne datoteke tako, kot Navigator odpre zip: `Enter` na `.eml` (eno sporočilo) ali `.mbox`
(poštni predal z mnogimi) vstopi vanjo. Kar je v njej, si ogledate s `F3`, priponke pa prekopirate na drugo ploščo s
`F5`. V njej ni mogoče ničesar spremeniti.

## Kaj je v njej

`.mbox` vsebuje po eno mapo za vsako sporočilo, oštevilčeno v vrstnem redu, v katerem so sporočila v datoteki, z
datumom in zadevo: `12 2026-12-01 Račun za november`. `.eml` vsebuje iste datoteke neposredno.

| Datoteka | Kaj je to |
|---|---|
| `message.txt` | Od koga in komu je, datum in zadeva, nato besedilo sporočila |
| `message.html` | Različica sporočila v HTML, kadar jo ima (`F3` jo prikaže oblikovano) |
| `message.eml` | Sporočilo, kot je v datoteki, z vsemi glavami |
| Vsaka priponka | Pod lastnim imenom. Dve priponki z istim imenom sta oštevilčeni (`data (2).csv`); priponka brez imena se imenuje `attachment-N` |
| Posredovano sporočilo | Kot `Subject.eml`, v katero `Enter` nato prav tako vstopi |

## Druge poštne datoteke

Poštna datoteka brez ene od teh pripon (Thunderbirdov `Inbox`, posamezna datoteka iz Maildira) se odpre s
`Ctrl+PgDn` (`Datoteka > Arhiv > Odpri arhiv`) na njej.

Velik poštni predal se prebere enkrat ob odpiranju, pod oknom, ki ga `Esc` ustavi.

## Nastavitve

`[plugin_mail] enter_opens_mail` v `navigator.ini` (na začetku vklopljeno): ko je izklopljeno, `Enter` na `.eml` ali
`.mbox` to odpre kot vsako drugo datoteko, v vašem poštnem programu; `Ctrl+PgDn` še vedno vstopi vanjo. Sprememba velja
od naslednjega zagona.
