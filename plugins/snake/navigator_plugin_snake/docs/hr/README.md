# Zmija

Vodite zmiju po polju do njezine hrane. Svaki zalogaj produži je za jedan dio i donosi bodove; sudar sa zidom ili sa
samom sobom završava igru. Odaberite `≡ > Igre > Zmija`.

## Igranje

Igra čeka prvu strelicu. Zatim zmija nastavlja u smjeru u koji je posljednji put skrenuta:

| Tipka | Što radi |
|---|---|
| Strelice | Skreću. Dva brza skretanja pamte se oba, pa i tijesno okretanje u U radi; skretanje ravno unatrag se zanemaruje |
| `Space`, `F3` | Pauza, ili nastavak (i strelica nastavlja) |
| `F2` | Nova igra |
| `F4` | Najbolji rezultati |
| `F5` | Postavke |
| `Esc` | Zatvara prozor |

Igra se sama pauzira kad god prijeđete u drugi prozor. Bodovi, duljina zmije, brzina i dosadašnji rekord prikazani su
iznad polja. Popunite cijelo polje i pobijedili ste.

## Bodovanje

Zalogaj donosi onoliko bodova kolika je brzina (od 1 do 9), dvostruko više sa zidovima: brže i teže igre donose više
bodova.

## Najbolji rezultati

Čuva se deset najboljih igara, odvojeno sa zidovima i bez njih. Igra dovoljno dobra za listu traži vaše ime.

## Postavke

| Mogućnost | Što radi |
|---|---|
| Brzina | Od 1 (najsporije) do 9 |
| Zidovi | Sa zidovima rub polja završava igru. Bez, zmija izlazi na drugoj strani (za pola bodova) |

OK pokreće novu igru. Obje se postavke čuvaju u `navigator.ini` pod `[plugin_snake]` (`speed`, `walls`).
