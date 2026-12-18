# Mine

Igra minsko polje: nekatere celice polja skrivajo mine. Odprite vsako celico, ki ni mina; odprta celica pove, koliko
min se je dotika. Odprete mino in igra je izgubljena. Izberite `≡ > Igre > Mine`.

## Igranje

Vaša prva celica nikoli ni mina in odpre območje, od koder lahko začnete. Celica brez min okoli sebe odpre tudi svoje
sosede. Celico, za katero ste prepričani, označite z zastavico; števec nad poljem kaže preostale mine, zmanjšane za
vaše zastavice.

| Miška | Kaj naredi |
|---|---|
| Levi gumb | Odpre celico. Na odprti številki, okoli katere so postavljene vse zastavice, odpre vse druge celice okoli nje |
| Desni gumb | Na celico postavi zastavico; znova, vprašaj (glejte *Nastavitve igre*); znova, nič |
| Srednji gumb | Odpre okolico odprte številke, kot to na njej naredi levi gumb |

| Tipka | Kaj naredi |
|---|---|
| Puščice, `Home`, `End`, `PgUp`, `PgDn` | Premikajo kazalec |
| `Space`, `Enter` | Odpre celico ali okolico odprte številke |
| `F`, `Ins` | Zastavica, vprašaj, nič |
| `F2` | Nova igra |
| `F4` | Najboljši časi |
| `F5` | Nastavitve igre |
| `Esc` | Zapre okno |

Ura se zažene s prvo celico in se ustavi, kadar ste v drugem oknu.

## Najboljši časi

Za vsako polje se hrani deset najboljših časov. Čas, ki je dovolj dober za seznam, vas vpraša za ime.

## Nastavitve igre

| Izbira | Kaj naredi |
|---|---|
| Polje | Začetnik (9 × 9, 10 min), Srednji (16 × 16, 40 min), Ekspert (30 × 16, 99 min) ali Po meri |
| Širina, Višina, Mine | Polje po meri: široko od 5 do 30, visoko od 5 do 16, vsaj ena mina in ena prosta celica |
| Vprašaji | Drugi desni klik na zastavico naredi vprašaj; če je izklopljeno, odstrani zastavico |

OK začne novo igro. Hranijo se v `navigator.ini` pod `[plugin_mines]`.
