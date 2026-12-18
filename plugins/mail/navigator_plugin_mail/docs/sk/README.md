# Pošta

Zásuvný modul mail otvára poštové súbory tak, ako Navigator otvára zip: `Enter` na `.eml` (jedna správa) alebo `.mbox`
(schránka s mnohými správami) vojde dovnútra. Čo je vnútri, si pozriete pomocou `F3` a prílohy skopírujete na druhý
panel pomocou `F5`. Vnútri sa nedá nič zmeniť.

## Čo je vnútri

`.mbox` obsahuje jeden adresár pre každú správu, očíslovaný v poradí, v akom sú správy v súbore, s dátumom a
predmetom: `12 2026-12-01 Faktúra za november`. `.eml` obsahuje tie isté súbory priamo.

| Súbor | Čo to je |
|---|---|
| `message.txt` | Od koho a komu je, dátum a predmet, potom text správy |
| `message.html` | HTML verzia správy, ak ju má (`F3` ju zobrazí vysádzanú) |
| `message.eml` | Správa tak, ako je v súbore, aj so všetkými hlavičkami |
| Každá príloha | Pod vlastným názvom. Dve prílohy s rovnakým názvom sa očíslujú (`data (2).csv`); príloha bez názvu sa volá `attachment-N` |
| Preposlaná správa | Ako `Subject.eml`, do ktorej `Enter` zasa vojde |

## Iné poštové súbory

Poštový súbor bez jednej z týchto prípon (`Inbox` z Thunderbirdu, jeden súbor z Maildiru) sa otvorí stlačením
`Ctrl+PgDn` (`Súbor > Archív > Otvoriť archív`) na ňom.

Veľká schránka sa pri otvorení prečíta raz, pod oknom, ktoré `Esc` zastaví.

## Nastavenia

`[plugin_mail] enter_opens_mail` v `navigator.ini` (na začiatku zapnuté): ak je vypnuté, `Enter` na `.eml` alebo
`.mbox` ho otvorí ako akýkoľvek iný súbor, vo vašom poštovom programe; `Ctrl+PgDn` stále vojde dovnútra. Zmena platí od
nasledujúceho spustenia.
