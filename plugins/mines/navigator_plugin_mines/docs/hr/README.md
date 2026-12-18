# Mine

Igra minskog polja: neke ćelije polja skrivaju mine. Otvorite svaku ćeliju koja nije mina; otvorena ćelija pokazuje
koliko mina je dodiruje. Otvorite li minu, igra je izgubljena. Odaberite `≡ > Igre > Mine`.

## Igranje

Prva ćelija nikad nije mina i otvara područje od kojeg možete krenuti. Ćelija bez mina oko sebe otvara i svoje
susjede. Ćeliju u koju ste sigurni označite zastavicom; brojač iznad polja pokazuje preostale mine, umanjene za vaše
zastavice.

| Miš | Što radi |
|---|---|
| Lijeva tipka | Otvara ćeliju. Na otvorenom broju čije su sve zastavice postavljene otvara sve ostale ćelije oko njega |
| Desna tipka | Stavlja zastavicu na ćeliju; ponovno, upitnik (vidi Postavke); ponovno, ništa |
| Srednja tipka | Otvara oko otvorenog broja, kao što to na njemu čini lijeva tipka |

| Tipka | Što radi |
|---|---|
| Strelice, `Home`, `End`, `PgUp`, `PgDn` | Pomiču pokazivač |
| `Space`, `Enter` | Otvara ćeliju, ili oko otvorenog broja |
| `F`, `Ins` | Zastavica, upitnik, ništa |
| `F2` | Nova igra |
| `F4` | Najbolja vremena |
| `F5` | Postavke |
| `Esc` | Zatvara prozor |

Sat kreće s prvom ćelijom i stoji dok ste u drugom prozoru.

## Najbolja vremena

Za svako polje čuva se deset najboljih vremena. Vrijeme dovoljno dobro za listu traži vaše ime.

## Postavke

| Mogućnost | Što radi |
|---|---|
| Polje | Početnik (9 × 9, 10 mina), Srednji (16 × 16, 40 mina), Stručnjak (30 × 16, 99 mina) ili Vlastito |
| Širina, Visina, Mine | Vlastito polje: širine od 5 do 30, visine od 5 do 16, barem jedna mina i jedna slobodna ćelija |
| Upitnici | Drugi desni klik na zastavicu stavlja upitnik; kad je isključeno, uklanja zastavicu |

OK pokreće novu igru. Čuvaju se u `navigator.ini` pod `[plugin_mines]`.
