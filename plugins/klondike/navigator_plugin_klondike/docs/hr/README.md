# Pasijans Klondike

Pasijans za jednog igrača. Odaberite `≡ > Igre > Pasijans Klondike`.

## Pravila

Špil se dijeli u sedam stupaca, a zadnja karta svakoga okrenuta je licem prema gore; ostatak je talon, gore lijevo.
Sve 52 karte treba prenijeti na četiri temelja, gore desno: svaki počinje asom i slaže se uzlazno u jednom znaku do
kralja.

- U stupcima karta ide na kartu za jedan veću i druge boje (crvena 7 na crnu 8). Niz složen na taj način pomiče se
  zajedno.
- Prazan stupac prima samo kralja (sa svime što je na njemu složeno).
- Kad se okrenute karte nekog stupca maknu, karta ispod njih se okreće.
- Talon dijeli na otpad pokraj sebe, jednu po jednu kartu ili po tri (vidi Postavke); igrati se može samo gornja
  karta otpada. Kad se talon isprazni, uzima otpad natrag i ponovno dijeli.

## Igranje

Mišem: kliknite kartu da biste je podigli, zajedno s kartama na njoj; kliknite hrpu da biste ih ondje spustili.
Klik na talon vuče karte. Dvostruki klik šalje kartu na njezin temelj.

| Tipka | Što radi |
|---|---|
| `Left`, `Right` | Pomiče pokazivač s hrpe na hrpu |
| `1`–`7` | Ide na taj stupac |
| `Up`, `Down` | U stupcu, karta koja će se podići (a s njom i one ispod nje) |
| `Enter` | Podiže, ili spušta na hrpu pod pokazivačem |
| `Esc` | Vraća ono što je podignuto (kad ništa nije podignuto: zatvara prozor) |
| `Space` | Vuče iz talona |
| `F`, `Ins` | Šalje kartu pod pokazivačem na njezin temelj |
| `Ctrl+Z`, `Alt+Backspace` | Poništi |
| `F3` | Odloži ostatak: kad su sve karte okrenute, sve što je preostalo samo odlazi na temelje |
| `F2` | Novo dijeljenje |
| `F4` | Rezultati |
| `F5` | Postavke |

Ono što ste podigli prikazano je žutom bojom. Neokrenute karte nekog stupca sažete su u jednu kartu na kojoj je
njihov broj. Potezi i vrijeme prikazani su iznad stola; sat kreće s vašim prvim potezom i stoji dok ste u drugom
prozoru.

## Rezultati

Za svaki način vučenja: odigrana i dobivena dijeljenja, najbrža pobjeda i pobjeda s najmanje poteza. Dijeljenje se
računa kao odigrano čim u njemu povučete potez.

## Postavke

Vučenje jedne po jedne karte ili po tri (teže). OK ponovno dijeli. Čuva se u `navigator.ini` kao `draw` pod
`[plugin_klondike]`.
