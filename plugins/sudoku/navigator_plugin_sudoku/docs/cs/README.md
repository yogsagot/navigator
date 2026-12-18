# Sudoku

Vyplňte mřížku tak, aby každý řádek, každý sloupec a každý čtverec 3 × 3 obsahoval číslice 1 až 9, každou právě
jednou. Zvolte `≡ > Hry > Sudoku`. Každá úloha se vytváří nově a má právě jedno řešení.

## Hraní

| Klávesa | Co dělá |
|---|---|
| Šipky | Přesouvají kurzor (za okrajem dokola na druhou stranu) |
| `1`–`9` | Zapíše číslici; táž číslice znovu ji smaže |
| `Del`, `Backspace`, `0` | Vymaže pole |
| `Ins`, `P` | Zapne nebo vypne režim Tužka: číslice pak píší poznámky |
| `Alt+1`–`Alt+9` | Poznámka, v kterémkoli režimu |
| `F3` | Nápověda |
| `F6` | Kontrola |
| `Ctrl+Z`, `Alt+Backspace` / `Ctrl+Y` | Zpět / Znovu |
| `F2` | Nová hra |
| `F4` | Rekordy |
| `F5` | Volby |
| `Esc` | Zavře okno |

Klepnutí vybere pole. Vlastní číslice úlohy jsou tučné a nelze je změnit. Číslice, která koliduje s jinou ve svém
řádku, sloupci nebo čtverci, se zobrazí červeně a každé pole s číslicí pod kurzorem se označí.

**Poznámky**: malé číslice v poli (zobrazí se nejvýše tři; řádek pod mřížkou vypíše všechny poznámky pole pod
kurzorem). Zapsání číslice ji odebere z poznámek v okolí.

**Nápověda** vyplní jedno pole a řekne proč: jediná číslice, která se do něj hodí, nebo jediné zbývající místo pro
číslici v jejím řádku, sloupci nebo čtverci. **Kontrola** označí špatně zapsaná pole, až do vašeho dalšího tahu.

## Návrat k úloze

Zavřete-li okno nebo ukončíte-li Navigator s nedokončenou úlohou, vrátí se taková, jak jste ji nechali (s poznámkami,
časem a vším), až příště otevřete Sudoku. `F2` místo toho začne novou.

## Rekordy

Pro každou obtížnost se uchovává deset nejlepších časů. Úloha vyřešená s nápovědou se do pořadí nepočítá.

## Volby

| Obtížnost | Co řešení vyžaduje |
|---|---|
| Lehká | Jen pole, do kterých se hodí jediná číslice; nejméně 36 zadaných číslic |
| Střední | Také číslice s jediným zbývajícím místem v řádku, sloupci nebo čtverci |
| Těžká | Víc než to: dvojice, řetězce nebo zkoušení číslice |

OK vytvoří novou úlohu. Obtížnost se ukládá v `navigator.ini` jako `difficulty` v sekci `[plugin_sudoku]`.
