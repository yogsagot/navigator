# Snake

Prowadź węża po planszy do jedzenia. Każdy kęs wydłuża go o jedno pole i daje punkty; wjechanie w ścianę lub w samego siebie kończy grę. Wybierz `≡ > Gry > Snake`.

## Gra

Gra czeka na pierwszą strzałkę. Potem wąż porusza się dalej w kierunku, w którym ostatnio skręcił:

| Klawisz | Działanie |
|---|---|
| Strzałki | Skręt. Dwa szybkie skręty są zapamiętywane oba, więc ciasne zawracanie się udaje; skręt prosto do tyłu jest ignorowany |
| `Space`, `F3` | Pauza albo wznowienie (strzałka też wznawia grę) |
| `F2` | Nowa gra |
| `F4` | Najlepsze wyniki |
| `F5` | Ustawienia |
| `Esc` | Zamyka okno |

Gra sama się wstrzymuje, gdy przełączasz się do innego okna. Wynik, długość węża, prędkość i dotychczasowy rekord są pokazywane nad planszą. Zapełnij całą planszę, a wygrasz.

## Punktacja

Kęs daje tyle punktów, ile wynosi prędkość (od 1 do 9), a przy włączonych ścianach dwa razy tyle: szybsze i trudniejsze gry dają więcej punktów.

## Najlepsze wyniki

Przechowywanych jest dziesięć najlepszych gier, osobno ze ścianami i bez nich. Gra wystarczająco dobra, by trafić na listę, pyta o twoje imię.

## Ustawienia

| Opcja | Działanie |
|---|---|
| Prędkość | Od 1 (najwolniej) do 9 |
| Ściany | Są, krawędź planszy kończy grę. Brak, wąż wychodzi z drugiej strony (za pół punktów) |

OK zaczyna nową grę. Oba ustawienia są zapisywane w `navigator.ini` w sekcji `[plugin_snake]` (`speed`, `walls`).
