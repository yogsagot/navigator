# Edytor

`F4` otwiera plik pod kursorem w edytorze. Każde polecenie jest też w menu *Edytor*, które jest na pasku menu, gdy
edytor jest otwarty.

![Edytor z plikiem Pythona: tekst w kolorach, a na dolnej ramce wiersz, kolumna, koniec wiersza i kodowanie](shots/editor.svg)

## Klawisze

| Klawisz | Co robi |
|---|---|
| `F2` | Zapisuje |
| `Shift+F2` | Zapisuje pod inną nazwą |
| `Ctrl+F4` | Zamyka edytor; jeśli tekst zmieniono, najpierw pyta |
| `Alt+Backspace` | Cofa |
| `Alt+Shift+Backspace` | Ponawia |
| `Ctrl+Y` | Usuwa wiersz |
| `Ctrl+Backspace` | Usuwa słowo na lewo |
| `Ctrl+N` | Wstawia wiersz |
| `F7`, `Ctrl+F7` | [Szukanie i zamiana](#szukanie-i-zamiana) |
| `Alt+G` | [Przejście do wiersza](#przejście-do-wiersza) |
| `Alt+PgUp` | Lista plików edytowanych wcześniej |

## Otwieranie pliku

| Klawisz lub pozycja | Co otwiera |
|---|---|
| `F4` | Plik pod kursorem |
| `Alt+F4`, `Ctrl+K`, *Plik > Edytuj > Inny edytor* | Plik pod kursorem w drugim edytorze: zobacz niżej |
| `Shift+F4`, *Plik > Edytuj > Nowy plik* | Plik, którego nazwę podasz w [oknie wyboru pliku](dialogs.md#wybieranie-pliku). Nazwa, której jeszcze nie ma, powstaje przy zapisie |
| *Plik > Edytuj > Otwórz* | Plik wybrany w oknie wyboru pliku, bez potrzeby menedżera plików. Nazwa, której jeszcze nie ma, powstaje przy zapisie |
| `Alt+PgUp` | Plik z listy plików edytowanych wcześniej |

`F4` używa edytora programu Navigator, a *Inny edytor* innego programu: tego, który `editors.ini` podaje dla pliku
([skojarzenia plików](user-menu.md#powiązania-plików)), a w przeciwnym razie listy edytorów zainstalowanych
w terminalu, takich jak `vim` czy `nano`; wybrany działa we własnym oknie. Gdy na stronie
[System](settings.md#system) ustawień odznaczone jest *Wbudowany edytor*, oba klawisze zamieniają się rolami: `F4`
uruchamia program z `editors.ini`, a w przeciwnym razie `$EDITOR`, zaś *Inny edytor* używa edytora programu
Navigator. `Ctrl+K` jest po to, że wiele menedżerów okien zamyka terminal na `Alt+F4`.

`F4` na katalogu otwiera jego [atrybuty pliku](file-operations.md#atrybuty-plików).

Plik edytowany wcześniej otwiera się tam, gdzie go zostawiono.

## Bloki i schowek

Aby zaznaczyć blok, przytrzymaj `Shift` podczas przesuwania kursora albo przeciągnij myszą.

| Klawisz | Co robi |
|---|---|
| `Ctrl+Ins`, `Ctrl+C` | Kopiuje blok |
| `Shift+Del`, `Ctrl+X` | Wycina blok |
| `Shift+Ins`, `Ctrl+V` | Wkleja |
| `Ctrl+Del` | Usuwa blok |
| `Alt+Shift+I`, `Alt+Shift+O` | Zwiększa i zmniejsza wcięcie bloku |
| `Alt+Shift+U`, `Alt+Shift+L` | Zamienia litery bloku na wielkie, na małe |
| `Alt+T` | Sortuje wiersze bloku |
| `Alt+H` | Ukrywa lub pokazuje blok |

[Kopiowanie i wklejanie](clipboard.md) wyjaśnia, które klawisze kopiowania i wklejania działają w którym terminalu.

Podmenu *Opcje* przełącza zachowanie tego okna, na przykład automatyczne wcięcia, numery wierszy i podświetlanie
składni. To, z czym startuje nowy edytor, ustawia się na stronie [Edytor/podgląd](settings.md#edytorpodgląd)
ustawień.

## Szukanie i zamiana

`F7` szuka tekstu, a `Ctrl+F7` go zamienia. `Shift+F7` powtarza ostatnie szukanie, łącznie z zamianą.

Okno otwiera się z domysłem, czego szukasz: z zaznaczonym tekstem, jeśli mieści się w jednym wierszu, a w przeciwnym
razie ze słowem pod kursorem.

![Okno Zamień edytora: szukany tekst, nowy tekst, opcje, kierunek, zakres i początek](shots/editor-replace.svg)

- *Szukany tekst* to tekst, którego się szuka. `Down` w tym polu otwiera historię wcześniejszych wyszukiwań.
- *Nowy tekst*, przy zamianie, to to, co ma się znaleźć na jego miejscu.

### Opcje

- *Wielkość liter* odróżnia wielkie litery od małych.
- *Całe wyrazy* pomija dopasowanie, które jest częścią dłuższego słowa.
- *Pytaj przy zamianie* pyta przed każdą zamianą: *Tak*, *Nie*, *Wszystko* dla tej i każdej następnej albo
  *Anuluj*.

### Gdzie szukać

- *Kierunek*: *Do przodu* w stronę końca tekstu albo *Wstecz* w stronę jego początku.
- *Zakres*: *Globalnie* przeszukuje cały tekst, *Zaznaczony tekst* tylko zaznaczony blok.
- *Początek*: *Od początku* zaczyna od początku zakresu, *Od kursora* od kursora.

### Zamiana

*OK* zamienia pierwsze dopasowanie. *Zamień wsz.* zamienia wszystkie i podaje, ile ich zamieniono. Każdą zamianę
można cofnąć osobno.

### Pasek szukania

`Ctrl+F` i `Ctrl+R` otwierają zamiast okna pasek wewnątrz okna edytora. Szuka on w trakcie pisania, podświetla każde
dopasowanie na ekranie i potrafi szukać według wyrażenia regularnego.

## Przejście do wiersza

![Okno Idź do wiersza z liczbą 120, wpisaną ostatnio, w swoim polu](shots/go-to-line.svg)

`Alt+G` pyta o numer wiersza i stawia kursor w tym wierszu. Wiersze liczy się od 1. Okno otwiera się z liczbą
wpisaną ostatnio.

## Marginesy

![Okno Marginesy: lewy margines 0, prawy margines 72 i wcięcie akapitu 4](shots/margins.svg)

*Edytor > Akapit > Marginesy* ustawia trzy liczby, między którymi działa formatowanie akapitów. Dotyczą tylko tego
okna edytora; wartości początkowe pochodzą z ustawień edytora.

- *Lewy margines* to kolumna, od której zaczyna się każdy wiersz.
- *Prawy margines* to ostatnia kolumna, do której może sięgać wiersz.
- *Akapit* to kolumna, od której zaczyna się pierwszy wiersz akapitu.

Aby sformatować akapit, zaznacz go jako blok i naciśnij `Alt+J`, by go wyjustować, `Alt+L`, by wyrównać do lewego
marginesu, `Alt+R` do prawego albo `Alt+C`, by go wyśrodkować. Cały blok jest traktowany jako jeden akapit.

## Podświetlanie składni

Edytor i podgląd kolorują tekst programu, strony WWW, pliku konfiguracyjnego i wielu innych według tego, czym jest
każda część. To, jakie kolorowanie dostaje plik, rozstrzyga jego nazwa, w `highlight.ini`, a w przypadku skryptu
bez znanego rozszerzenia jego pierwszy wiersz, taki jak `#!/bin/sh`: *Opcje > Plik podświetlania* otwiera ten plik
w edytorze.

```ini
[*.conf]
lexer = ini

[*.txt]
lexer = none
autowrap = on
right_margin = 72
```

- Każda sekcja to [maska plików](panels.md#maski-plików). Pierwsza sekcja, która pasuje do pliku i podaje `lexer`,
  wybiera język; plik, którego nie obejmuje żadna sekcja, zostaje do odgadnięcia przez Pygments.
- `lexer` podaje język tak, jak nazywa go Pygments (`python3 -m pygments -L lexers` je wypisuje). `none` niczego nie
  koloruje; `auto` pozwala Pygments odgadnąć język z nazwy i zawartości.
- Sekcja może też ustawić opcje edytora dla tych plików, pod nazwami, jakie mają w sekcji `[editor]` pliku
  `navigator.ini`: `auto_indent`, `insert_tabs`, `line_numbers`, `soft_wrap`, `autowrap`, `right_margin`,
  `line_ending` i inne. Każda pochodzi z pierwszej pasującej sekcji, która ją ustawia. Komentarze w samym pliku
  wymieniają je wszystkie. Plik edytowany wcześniej zachowuje opcje, z jakimi go zostawiono.

Dla jednego okna *Edytor > Typ pliku* (`Ctrl+Shift+H`) wybiera inny język, a *Edytor > Opcje > Podświetl składnię*
wyłącza i włącza kolorowanie. Kolory pochodzą z motywu.
