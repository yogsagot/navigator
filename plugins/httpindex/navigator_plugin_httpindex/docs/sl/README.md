# Mape HTTP

Vtičnik Mape HTTP odpre na plošči izpis mape s spletnega strežnika: strani, ki jih Apache, nginx, lighttpd, Caddy ali
`python -m http.server` naredijo iz mape, na primer zrcalo distribucije, prenosi strežnika za gradnjo ali deljena
mapa sodelavca. Njihove datoteke so izpisane kot datoteke mape. `F3` eno prikaže, `F5` kopira datoteke na drugo
ploščo, `Enter` pa vstopi v mapo.

## Odpiranje

- `Orodja > Povezava > Mapa HTTP...` ali *Mapa HTTP...* pod *Povezava* v seznamu `Alt+F1`/`Alt+F2`: vpišite
  naslov, na primer `https://mirror.example.org/pub/`.
- V ukazni vrstici ob zagonu: `nav https://mirror.example.org/pub/`.

`Alt+H` (Prekini povezavo) jo zapre, kot zapre vsako povezavo.

## Kaj je prikazano

Imena prihajajo iz hiperpovezav na strani: vsaka hiperpovezava na nekaj v tej mapi je vnos, tista, ki se konča z
`/`, pa je mapa. Hiperpovezave drugam, hiperpovezave strani za razvrščanje in njena nadrejena mapa so izpuščene. Čas
in velikost sta takšna, kot ju kaže stran. Mnogi strežniki velikost zaokrožijo (`12K`), zato so velikosti na plošči
lahko približne; pri prikazu ali kopiranju se uporabi točna velikost strežnika.

`F3` bere veliko datoteko po kosih, kadar strežnik to dovoli, zato se velika datoteka odpre takoj. Sicer se datoteka
najprej prenese cela. Pisati ni mogoče: kopiranje na ploščo, brisanje, preimenovanje in ustvarjanje map so
onemogočeni (sivi).

## Gesla

Strežnik, ki zahteva geslo, potrebuje v naslovu uporabniško ime: `https://ann@files.example.org/private/`. Navigator
nato vpraša za geslo, *Shrani v zbirko ključev* pa ga shrani v zbirko ključev namizja. Pošlje se samo temu
strežniku in se ne posreduje tja, kamor strežnik preusmeri.

Za vse, kar potrebuje geslo, raje uporabite naslove `https://`: prek `http://` potuje geslo nešifrirano.
