# Stabla mapa

Stablo prikazuje mape tako da su mape u njima uvučene ispod.

| Tipka | Što radi |
|---|---|
| `Up`, `Down` | Pomiču pokazivač |
| `Right` | Otvara mapu i ulazi u nju |
| `Left` | Prelazi u mapu u kojoj se nalazi |
| `+`, `-` ili `Space` | Otvaraju ili zatvaraju mapu |
| `*` | Otvara svaku mapu |
| `Enter` | Bira mapu |
| `Ctrl+S` | Traženje: utipkajte početak naziva; `/` nastavlja unutar pronađene mape |

Stablo prikazuje skrivene mape kad ih prikazuje i ploča (`Ctrl+H`).

## Stablo uz ploču

`Ctrl+T` stavlja stablo na mjesto ploče koja nije aktivna. Ono prati aktivnu ploču, a ploča prati njega:
zaustavljanje pokazivača na mapi u stablu prikazuje tu mapu u ploči. Ako *Automatski mijenjaj mapu* nije označeno
na stranici [Ploče datoteka](settings.md#ploče-datoteka) u postavkama, to čini samo `Enter`.

![Stablo mapa na mjestu ploče, s putanjom mape i brojem njezinih datoteka ispod](shots/tree-panel.svg)

## Promjena mape

`Alt+T` otvara stablo u okviru iz kojeg se bira mapa aktivne ploče. *NovMap* stvara mapu ispod pokazivača, a
*Ponovo* ponovno čita stablo.

![Okvir Odaberi mapu: stablo s lijeve strane s pokazivačem na src i njegovi gumbi s desne](shots/change-directory.svg)

## Prozor stabla

![Prozor Stablo mapa: mape projekta, src otvoren i ispod pokazivača, a broj datoteka u njemu i njihova veličina pri dnu](shots/tree-window.svg)

*Disk > Stablo mapa* otvara stablo u vlastitom prozoru na radnoj površini, koji ostaje otvoren dok radite
drugdje. `Enter` na mapi šalje onamo aktivnu ploču aktivnog upravitelja datoteka. Prozor ima vlastiti izbornik
*Stablo*, s naredbama *Ponovo* (`Ctrl+R`), *Brzo traženje* (`Ctrl+S`) i *Zatvori*; zatvara ga i `Esc`.

## Veličine mapa

*Disk > Veličine mapa* mjeri mapu aktivne ploče i navodi što je u njoj po veličini, da vidite što zauzima
prostor.

![Prozor Veličine mapa: veličina svake stavke, njezin udio kao traka i koliko stavki sadrži, najveće prvo](shots/directory-sizes.svg)

| Tipka | Što radi |
|---|---|
| `Enter`, `Right` | Ulaze u mapu |
| `Backspace`, `Left` | Vraćaju se van |
| `Ctrl+N`, `Ctrl+S`, `Ctrl+E` | Razvrstavaju po nazivu, veličini, broju stavki; ponovno obrće redoslijed |
| `Ctrl+A` | Prebacuje između veličine sadržaja i prostora zauzetog na disku |
| `F8`, `Del` | Brišu, kao u ploči |
| `Ctrl+R` | Ponovno mjeri |
