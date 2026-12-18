# Reversi

Društvena igra na ploči za dvije strane, tamnu i svijetlu. Igrajte protiv računala ili protiv druge osobe za istom
tipkovnicom. Odaberite `≡ > Igre > Reversi`.

## Pravila

Svaki potez stavlja žeton vaše boje na prazno polje tako da između njega i nekog drugog vašeg žetona zarobi ravnu
liniju (vodoravnu, okomitu ili dijagonalnu) žetona druge strane. Svaki zarobljeni žeton okreće se u vašu boju. Tamni
igra prvi. Strana bez mogućeg poteza preskače potez; kad nijedna strana ne može igrati, igra je gotova i pobjeđuje
strana s više žetona.

## Igranje

Polja na koja možete igrati označena su malom točkom.

| Tipka | Što radi |
|---|---|
| Strelice | Pomiču pokazivač |
| `Enter`, `Space` | Igra na polje pod pokazivačem |
| `Ctrl+Z`, `Alt+Backspace` | Poništi: protiv računala, natrag do vašeg posljednjeg poteza |
| `F2` | Nova igra |
| `F4` | Vaš omjer protiv računala |
| `F5` | Postavke |
| `Esc` | Zatvara prozor |

Klik na polje igra na njega. Žetoni svake strane prebrojani su iznad ploče. Ispod nje prozor kaže tko je na potezu,
na koje je polje igralo računalo, kad neka strana preskače potez i tko je pobijedio. Posljednji potez računala
prikazan je na drugoj boji.

## Rezultati

Igre koje ste dobili, izgubili i odigrali neriješeno protiv računala čuvaju se za svaku jačinu.

## Postavke

| Mogućnost | Što radi |
|---|---|
| Protivnik | Računalo ili druga osoba (izmjenjujete se za tipkovnicom) |
| Jačina | Lako (gleda jedan potez unaprijed i nije uvijek u pravu), Normalno (tri poteza unaprijed), Teško (razmišlja do sekunde po potezu, onoliko unaprijed koliko stigne) |
| Igrate s | Tamni, koji igra prvi, ili Svijetli |

OK pokreće novu igru. Čuvaju se u `navigator.ini` pod `[plugin_reversi]`.
