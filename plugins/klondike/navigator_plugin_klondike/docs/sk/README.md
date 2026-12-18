# Solitér Klondike

Kartová hra pre jedného hráča. Zvoľte `≡ > Hry > Solitér Klondike`.

## Pravidlá

Balíček sa rozdá do siedmich stĺpcov, posledná karta každého z nich je lícom nahor; zvyšok tvorí talón vľavo hore.
Presuňte všetkých 52 kariet na štyri základne vpravo hore: každá začína esom a stavia sa vzostupne v jednej farbe až
po kráľa.

- V stĺpcoch sa karta kladie na kartu o jednu hodnotu vyššiu opačnej farby (červená 7 na čiernu 8). Postupnosť
  zostavená takto sa presúva celá naraz.
- Do prázdneho stĺpca sa dá položiť len kráľ (spolu so všetkým, čo je na ňom postavené).
- Keď sa karty lícom nahor zo stĺpca presunú preč, karta pod nimi sa otočí lícom nahor.
- Talón rozdáva na odkladací balíček vedľa seba, po jednej karte alebo po troch (pozri *Nastavenie*); hrať sa dá
  len vrchnou kartou odkladacieho balíčka. Keď je talón prázdny, vezme si odkladací balíček späť a rozdáva znova.

## Ako hrať

Myšou: kliknutím na kartu ju zdvihnete spolu s kartami na nej; kliknutím na kôpku ich tam položíte. Kliknutie na
talón ťahá kartu. Dvojklik pošle kartu na jej základňu.

| Kláves | Čo robí |
|---|---|
| `Left`, `Right` | Posúva kurzor z kôpky na kôpku |
| `1`–`7` | Prejde na daný stĺpec |
| `Up`, `Down` | V stĺpci karta, ktorá sa zdvihne (a s ňou tie pod ňou) |
| `Enter` | Zdvihne karty, alebo ich položí na kôpku pod kurzorom |
| `Esc` | Vráti späť, čo ste zdvihli (ak nič nie je zdvihnuté: zatvorí okno) |
| `Space` | Ťahá z talónu |
| `F`, `Ins` | Pošle kartu pod kurzorom na jej základňu |
| `Ctrl+Z`, `Alt+Backspace` | Späť |
| `F3` | Dohrať zvyšok: keď sú všetky karty lícom nahor, všetko zvyšné prejde na základne samo |
| `F2` | Nové rozdanie |
| `F4` | Výsledky |
| `F5` | Nastavenie |

Čo ste zdvihli, sa zobrazuje žltou farbou. Karty stĺpca otočené rubom nahor sú zložené do jednej karty s ich počtom.
Ťahy a čas sa zobrazujú nad stolom; hodiny sa spustia vaším prvým ťahom a zastavia sa, kým ste v inom okne.

## Výsledky

Pre každý spôsob ťahania: odohrané a vyhrané rozdania, najrýchlejšia výhra a výhra na najmenej ťahov. Rozdanie sa
počíta ako odohrané, keď ste v ňom urobili ťah.

## Nastavenie

*Ťahanie*: *Po jednej karte* alebo *Po troch kartách (ťažšie)*. OK rozdá znova. Uchováva sa v `navigator.ini` ako `draw` v
sekcii `[plugin_klondike]`.
