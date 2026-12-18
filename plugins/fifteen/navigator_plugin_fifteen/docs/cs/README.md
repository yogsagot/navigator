# Patnáctka

Posuvný hlavolam: očíslované kameny ve čtverci s jedním volným místem, které je třeba posunout zpět do pořadí, 1 vlevo
nahoře a volné místo vpravo dole. Zvolte `≡ > Hry > Patnáctka`.

## Hraní

- Klávesa se šipkou posune kámen vedle volného místa do něj: `Left` posune kámen napravo od volného místa doleva.
- Klepnutí na kterýkoli kámen v řádku nebo sloupci volného místa posune jej i kameny mezi ním a volným místem, každý
  o jedno místo.
- Kámen, který už je na svém místě, se kreslí jinou barvou.

Tahy a čas jsou zobrazeny nad hrací plochou. Hodiny se spustí prvním tahem a stojí, dokud jste v jiném okně. Každé
zamíchání lze vyřešit.

| Klávesa | Co dělá |
|---|---|
| `F2` | Nová hra |
| `F4` | Nejlepší výsledky |
| `F5` | Volby |
| `Esc` | Zavře okno |

Totéž je v nabídce *Hra* okna a v jeho místní nabídce (pravým tlačítkem).

## Nejlepší výsledky

Pro každou velikost hrací plochy se uchovává deset nejlepších her: nejdříve ty s nejmenším počtem tahů, vedle nich čas.
Hra dost dobrá na to, aby se dostala do seznamu, se zeptá na vaše jméno.

## Volby

Velikost hrací plochy: 3 × 3 (osm kamenů), 4 × 4 (klasická patnáctka), 5 × 5 nebo 6 × 6. OK na ní začne novou hru.
Ukládá se v `navigator.ini` jako `size` v sekci `[plugin_fifteen]`.
