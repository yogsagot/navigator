# Reversi

Gra planszowa dla dwóch stron, ciemnych i jasnych. Graj z komputerem albo z drugą osobą przy tej samej klawiaturze. Wybierz `≡ > Gry > Reversi`.

## Zasady

Każdy ruch kładzie pionek twojego koloru na puste pole tak, aby zamknął on prostą linię (poziomą, pionową lub ukośną) pionków drugiej strony między sobą a innym twoim pionkiem. Każdy zamknięty pionek zostaje odwrócony na twój kolor. Ciemne zaczynają. Strona, która nie ma ruchu, pasuje; gdy żadna ze stron nie może wykonać ruchu, gra się kończy i wygrywa strona z większą liczbą pionków.

## Gra

Pola, na których możesz wykonać ruch, są oznaczone małą kropką.

| Klawisz | Działanie |
|---|---|
| Strzałki | Przesuwają kursor |
| `Enter`, `Space` | Gra na polu pod kursorem |
| `Ctrl+Z`, `Alt+Backspace` | Cofnij: w grze z komputerem do twojego ostatniego ruchu |
| `F2` | Nowa gra |
| `F4` | Twój bilans z komputerem |
| `F5` | Ustawienia |
| `Esc` | Zamyka okno |

Kliknięcie pola gra na nim. Pionki każdej strony są zliczane nad planszą. Pod nią okno podaje, czyj jest ruch, na którym polu zagrał komputer, kiedy strona pasuje i kto wygrał. Ostatni ruch komputera jest pokazany na innym kolorze.

## Wyniki

Gry wygrane, przegrane i zremisowane z komputerem są przechowywane osobno dla każdej siły.

## Ustawienia

| Opcja | Działanie |
|---|---|
| Przeciwnik | Komputer albo Druga osoba (gracie na zmianę przy klawiaturze) |
| Siła | Łatwy (patrzy jeden ruch naprzód i nie zawsze ma rację), Normalny (trzy ruchy naprzód), Trudny (myśli do sekundy nad ruchem, tak daleko naprzód, jak zdąży) |
| Grasz | Ciemne, które zaczynają, albo Jasne |

OK zaczyna nową grę. Ustawienia są zapisywane w `navigator.ini` w sekcji `[plugin_reversi]`.
