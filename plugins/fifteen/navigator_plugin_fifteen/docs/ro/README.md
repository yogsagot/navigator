# Cincisprezece

Puzzle-ul cu piese glisante: piese numerotate într-un pătrat cu un loc liber, care trebuie glisate înapoi în ordine,
cu 1 în stânga sus și locul liber în dreapta jos. Alegeți `≡ > Jocuri > Cincisprezece`.

## Jocul

- O tastă săgeată glisează în locul liber piesa de lângă el: `Left` mută spre stânga piesa din dreapta locului liber.
- Un clic pe orice piesă de pe rândul sau coloana locului liber o glisează pe ea și piesele dintre ea și locul liber,
  fiecare cu o poziție.
- O piesă aflată deja la locul ei este desenată în altă culoare.

Mutările și timpul sunt afișate deasupra tablei. Ceasul pornește la prima mutare și se oprește cât timp sunteți în
altă fereastră. Orice amestecare poate fi rezolvată.

| Tastă | Ce face |
|---|---|
| `F2` | Un joc nou |
| `F4` | Cele mai bune scoruri |
| `F5` | Configurare |
| `Esc` | Închide fereastra |

Aceleași se găsesc în meniul *Joc* al ferestrei și în meniul ei de clic dreapta.

## Cele mai bune scoruri

Se păstrează cele mai bune zece jocuri pentru fiecare mărime a tablei: cele cu cele mai puține mutări întâi, cu timpul
alături. Un joc destul de bun pentru listă vă cere numele.

## Configurare

Mărimea tablei: 3 × 3 (opt piese), 4 × 4 (clasicul cincisprezece), 5 × 5 sau 6 × 6. OK începe un joc nou pe ea. Este
păstrată în `navigator.ini` ca `size` sub `[plugin_fifteen]`.
