# Petnaest

Slagalica s kliznim pločicama: numerirane pločice u kvadratu s jednim praznim mjestom, koje treba pomicanjem vratiti
u redoslijed, s 1 gore lijevo i praznim mjestom dolje desno. Odaberite `≡ > Igre > Petnaest`.

## Igranje

- Tipka sa strelicom pomiče u prazno mjesto pločicu koja je uz njega: `Left` pomiče ulijevo pločicu desno od praznog
  mjesta.
- Klik na bilo koju pločicu u retku ili stupcu praznog mjesta pomiče nju i pločice između nje i praznog mjesta, svaku
  za jedno mjesto.
- Pločica koja je već na svome mjestu iscrtava se drugom bojom.

Potezi i vrijeme prikazani su iznad ploče. Sat kreće s prvim potezom i stoji dok ste u drugom prozoru. Svako
miješanje može se riješiti.

| Tipka | Što radi |
|---|---|
| `F2` | Nova igra |
| `F4` | Najbolji rezultati |
| `F5` | Postavke |
| `Esc` | Zatvara prozor |

Isto se nalazi u izborniku *Igra* prozora i u njegovom izborniku desnog klika.

## Najbolji rezultati

Za svaku veličinu ploče čuva se deset najboljih igara: prvo one s najmanje poteza, uz njih vrijeme. Igra dovoljno
dobra za listu traži vaše ime.

## Postavke

Veličina ploče: 3 × 3 (osam pločica), 4 × 4 (klasična petnaestica), 5 × 5 ili 6 × 6. OK pokreće novu igru te
veličine. Čuva se u `navigator.ini` kao `size` pod `[plugin_fifteen]`.
