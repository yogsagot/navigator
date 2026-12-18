# Pasjans Klondike

Pasjans dla jednego gracza. Wybierz `≡ > Gry > Pasjans Klondike`.

## Zasady

Talia jest rozkładana na siedem kolumn, ostatnia karta każdej z nich odkryta; reszta to stos rezerwowy w lewym górnym rogu. Przenieś wszystkie 52 karty na cztery stosy końcowe w prawym górnym rogu: każdy zaczyna się od asa i rośnie w jednym kolorze aż do króla.

- W kolumnach kartę kładzie się na kartę o jeden wyższą w przeciwnym kolorze (czerwoną 7 na czarną 8). Ułożony tak ciąg przenosi się razem.
- Na pustą kolumnę można położyć tylko króla (z tym, co na nim ułożono).
- Gdy odkryte karty kolumny zostaną przeniesione, karta pod nimi się odkrywa.
- Stos rezerwowy wykłada karty na stos odrzuconych obok siebie, po jednej albo po trzy (zob. Ustawienia); zagrać można tylko wierzchnią kartę stosu odrzuconych. Gdy stos rezerwowy się wyczerpie, zabiera z powrotem stos odrzuconych i wykłada od nowa.

## Gra

Myszą: kliknij kartę, aby ją podnieść razem z kartami leżącymi na niej; kliknij stos, aby je tam położyć. Kliknięcie stosu rezerwowego dobiera. Dwukrotne kliknięcie wysyła kartę na jej stos końcowy.

| Klawisz | Działanie |
|---|---|
| `Left`, `Right` | Przesuwa kursor ze stosu na stos |
| `1`–`7` | Przechodzi do tej kolumny |
| `Up`, `Down` | W kolumnie: karta do podniesienia (a z nią te pod nią) |
| `Enter` | Podnosi albo odkłada na stos pod kursorem |
| `Esc` | Odkłada z powrotem to, co podniesiono (gdy nic nie podniesiono: zamyka okno) |
| `Space` | Dobiera ze stosu rezerwowego |
| `F`, `Ins` | Wysyła kartę pod kursorem na jej stos końcowy |
| `Ctrl+Z`, `Alt+Backspace` | Cofnij |
| `F3` | Dołóż resztę: gdy wszystkie karty są odkryte, wszystko, co zostało, samo trafia na stosy końcowe |
| `F2` | Nowe rozdanie |
| `F4` | Wyniki |
| `F5` | Ustawienia |

Podniesione karty są pokazane na żółto. Zakryte karty kolumny są złożone w jedną kartę z ich liczbą. Ruchy i czas są pokazane nad stołem; zegar rusza z twoim pierwszym ruchem i staje, gdy jesteś w innym oknie.

## Wyniki

Dla każdego sposobu dobierania: rozegrane i wygrane rozdania, najszybsza wygrana i wygrana w najmniejszej liczbie ruchów. Rozdanie liczy się jako rozegrane, gdy tylko wykonasz w nim ruch.

## Ustawienia

*Dobieranie*: *Po jednej karcie* albo *Po trzy karty (trudniej)*. OK rozdaje od nowa. Jest zapisywane w `navigator.ini` jako `draw` w sekcji `[plugin_klondike]`.
