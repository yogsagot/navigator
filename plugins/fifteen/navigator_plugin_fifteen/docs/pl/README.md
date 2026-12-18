# Piętnastka

Układanka z przesuwanymi klockami: ponumerowane klocki w kwadracie z jednym pustym polem, które trzeba przesunąć z
powrotem we właściwej kolejności, z 1 w lewym górnym rogu i pustym polem w prawym dolnym. Wybierz
`≡ > Gry > Piętnastka`.

## Gra

- Klawisz strzałki wsuwa w puste pole klocek, który z nim sąsiaduje: `Left` przesuwa w lewo klocek leżący na prawo od
  pustego pola.
- Kliknięcie dowolnego klocka w wierszu lub kolumnie pustego pola przesuwa go oraz klocki między nim a pustym polem,
  każdy o jedno miejsce.
- Klocek, który jest już na swoim miejscu, jest rysowany innym kolorem.

Ruchy i czas są pokazane nad planszą. Zegar rusza z pierwszym ruchem i staje, gdy jesteś w innym oknie. Każde
wymieszanie da się rozwiązać.

| Klawisz | Działanie |
|---|---|
| `F2` | Nowa gra |
| `F4` | Najlepsze wyniki |
| `F5` | Ustawienia |
| `Esc` | Zamyka okno |

To samo jest w menu *Gra* okna i w jego menu pod prawym przyciskiem myszy.

## Najlepsze wyniki

Dla każdego rozmiaru planszy przechowywanych jest dziesięć najlepszych gier: najpierw te z najmniejszą liczbą ruchów,
obok nich czas. Gra wystarczająco dobra, by trafić na listę, pyta o twoje imię.

## Ustawienia

Rozmiar planszy: 3 × 3 (osiem klocków), 4 × 4 (klasyczna piętnastka), 5 × 5 lub 6 × 6. OK zaczyna na niej nową grę.
Jest zapisywany w `navigator.ini` jako `size` w sekcji `[plugin_fifteen]`.
