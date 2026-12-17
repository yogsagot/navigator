# Popis procesa

*Alati > Dodaci > Popis procesa* prikazuje pokrenute procese.

![Prozor Popis procesa: osam procesa s korisnikom, stanjem, udjelom procesora, memorijom i naredbom](shots/process-list.svg)

| Tipka | Što radi |
|---|---|
| Tipkanje, `F4` | Filtrira popis na procese čija naredba, naziv, korisnik ili broj sadrži tekst; `Esc` ga briše |
| `Ctrl+T` | Prikazuje procese kao stablo roditelja i potomaka |
| `Ctrl+H` | Prikazuje samo vaše procese |
| `Ctrl+P`, `Ctrl+U`, `Ctrl+E`, `Ctrl+L`, `Ctrl+Z`, `Ctrl+N` | Razvrstavaju po broju, korisniku, stanju, opterećenju procesora, memoriji, naredbi |
| `Left`, `Right` | Pomiču duge naredbe |
| `F3` | Prikazuje pojedinosti procesa |
| `F7` | Šalje signal koji odaberete |
| `F8`, `Del` | Završava proces, nakon pitanja |
| `Ctrl+R` | Ponovno čita popis |

Klik na naslov stupca razvrstava po njemu. Kad je signal odbijen zbog nedostatka dopuštenja, nudi vam se da ga
pošaljete kao root.

## Nadzor sustava

*Alati > Dodaci > Nadzor sustava* prikazuje opterećenje svakog procesora, upotrijebljenu memoriju i swap, te temperature i
brzine ventilatora koje stroj javlja.

![Prozor Nadzor sustava: traka za svaki procesor, memoriju i swap, te dvije temperature](shots/system-monitor.svg)
