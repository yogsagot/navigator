# Makra

Navigator ma dwa rodzaje makr: klawisze nagrywane i odtwarzane w dowolnym miejscu oraz makra zapisane w pliku dla
edytora.

## Makra klawiszy

Makro klawiszy to nagranie tego, co piszesz. Jest ich dziewięć, ponumerowanych od 1 do 9, i są zachowywane z jednej
sesji do następnej.

| Klawisz | Co robi |
|---|---|
| `Ctrl+J` `R` `1` do `9` | Zaczyna nagrywanie do tego makra |
| `Ctrl+J` `R` i dowolna cyfra podczas nagrywania | Kończy nagrywanie |
| `Ctrl+J` `1` do `9` | Odtwarza to makro |

Naciskaj klawisze jeden po drugim: `Ctrl+J`, potem `R`, potem cyfrę. Podczas nagrywania makra obok zegara widać
`>MACRO<`.

Nagrywane jest wszystko, co piszesz, i to, co wklejasz, w dowolnym oknie lub oknie dialogowym. Nagrywania nie można
zacząć ani zakończyć, gdy otwarte jest okno dialogowe, więc otwórz okno po rozpoczęciu i zamknij je przed
zakończeniem.

Gdy w konsoli lub w oknie poleceń działa program, `Ctrl+J` trafia do tego programu.

## Makra edytora

Makro edytora to lista poleceń edytora z nazwą. `Ctrl+J` `0` w [edytorze](editor.md) wypisuje makra dla
edytowanego pliku i odtwarza wybrane.

Makra są w `macros.ini`, który otwiera *Opcje > Konfiguracja > Plik makr*. Sekcja podaje pliki, dla których są jej
makra, maskami rozdzielonymi `;`. Sekcja `[*]` jest dla każdego pliku.

```ini
[*]
MACRO Date and time
  InsertDate
  PRINT ' '
  InsertTime
ENDMACRO

[*.c;*.h]
MACRO Block
  PRINT '{'^M'}'
  MoveUp
ENDMACRO
```

Każdy wiersz makra to jedno z tych:

| Wiersz | Co robi |
|---|---|
| `PRINT 'text', n` | Wpisuje tekst `n` razy; `n` można pominąć |
| `GOTOXY x, y` | Przesuwa kursor do kolumny `x` wiersza `y`, obie liczone od 0 |
| `GOTOX x`, `GOTOY y` | Przesuwa tylko do kolumny albo tylko do wiersza |
| `MARK n`, `GOTO n` | Ustawia znacznik `n`, od 1 do 9, albo do niego przechodzi |
| `Command, n` | Wykonuje polecenie edytora `n` razy |

W `PRINT` tekst pisze się w pojedynczych cudzysłowach, a `''` w ich wnętrzu oznacza cudzysłów. Poza cudzysłowami
`^M` to znak sterujący, tu `Enter`, a `#13` to znak podany kodem.

Polecenie zapisuje się nazwą, jaką nadał mu DOS Navigator, na przykład `WordLeft`, `MoveUp` czy `DelChar`, albo
jego nazwą w `keybindings.ini`, na przykład `word_left`. Nieznana nazwa jest pomijana, a program informuje, która.

Wiersz zaczynający się od `;` to komentarz.
