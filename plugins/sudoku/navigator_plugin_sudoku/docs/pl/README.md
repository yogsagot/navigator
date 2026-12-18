# Sudoku

Wypełnij diagram tak, aby każdy wiersz, każda kolumna i każdy kwadrat 3 × 3 zawierały cyfry od 1 do 9, każdą dokładnie raz. Wybierz `≡ > Gry > Sudoku`. Każda łamigłówka jest tworzona od nowa i ma dokładnie jedno rozwiązanie.

## Gra

| Klawisz | Działanie |
|---|---|
| Strzałki | Przesuwają kursor (za krawędzią: dookoła na drugą stronę) |
| `1`–`9` | Wpisuje cyfrę; ta sama cyfra ponownie ją usuwa |
| `Del`, `Backspace`, `0` | Czyści pole |
| `Ins`, `P` | Tryb ołówka włączony lub wyłączony: cyfry stają się wtedy notatkami |
| `Alt+1`–`Alt+9` | Notatka, w każdym trybie |
| `F3` | Podpowiedź |
| `F6` | Sprawdź |
| `Ctrl+Z`, `Alt+Backspace` / `Ctrl+Y` | Cofnij / Ponów |
| `F2` | Nowa gra |
| `F4` | Rekordy |
| `F5` | Ustawienia |
| `Esc` | Zamyka okno |

Kliknięcie wybiera pole. Cyfry samej łamigłówki są pogrubione i nie można ich zmienić. Cyfra, która koliduje z inną w swoim wierszu, kolumnie lub kwadracie, jest pokazana na czerwono, a każde pole z cyfrą spod kursora jest oznaczone.

**Notatki**: małe cyfry w polu (widać do trzech; wiersz pod diagramem wymienia wszystkie notatki pola pod kursorem). Wpisanie cyfry usuwa ją z notatek wokół.

**Podpowiedź** wypełnia jedno pole i mówi dlaczego: to jedyna cyfra, która do niego pasuje, albo jedyne miejsce, jakie zostało dla cyfry w jego wierszu, kolumnie lub kwadracie. **Sprawdź** oznacza pola wpisane błędnie, aż do twojego następnego ruchu.

## Powrót do łamigłówki

Jeśli zamkniesz okno albo wyjdziesz z Navigatora, nie kończąc łamigłówki, wróci ona taka, jaką ją zostawiłeś (z notatkami, czasem i całą resztą), gdy następnym razem otworzysz Sudoku. `F2` zaczyna zamiast tego nową.

## Rekordy

Dla każdego poziomu trudności przechowywanych jest dziesięć najlepszych czasów. Łamigłówka rozwiązana z podpowiedzią nie trafia na listę.

## Ustawienia

| Trudność | Czego wymaga rozwiązanie |
|---|---|
| Łatwy | Tylko pól, do których pasuje jedna jedyna cyfra; co najmniej 36 cyfr podanych |
| Średni | Także cyfr, którym zostało jedno miejsce w wierszu, kolumnie lub kwadracie |
| Trudny | Więcej: par, łańcuchów albo próbowania cyfry |

OK tworzy nową łamigłówkę. Ustawienie jest zapisywane w `navigator.ini` jako `difficulty` w sekcji `[plugin_sudoku]`.
