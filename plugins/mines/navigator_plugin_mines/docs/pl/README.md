# Saper

Gra w pole minowe: pod niektórymi polami planszy kryją się miny. Odkryj każde pole, które nie jest miną; odkryte pole pokazuje, ile min z nim sąsiaduje. Odkrycie miny oznacza przegraną. Wybierz `≡ > Gry > Saper`.

## Gra

Pierwsze odkryte pole nigdy nie jest miną i odsłania obszar, od którego można zacząć. Pole, wokół którego nie ma min, odkrywa także swoich sąsiadów. Pole, którego jesteś pewien, oznacz flagą; licznik nad planszą pokazuje pozostałe miny pomniejszone o twoje flagi.

| Mysz | Działanie |
|---|---|
| Lewy przycisk | Odkrywa pole. Na odkrytej liczbie, której wszystkie flagi są postawione, odkrywa wszystkie pozostałe pola wokół niej |
| Prawy przycisk | Stawia flagę na polu; ponownie: znak zapytania (zob. Ustawienia); ponownie: nic |
| Środkowy przycisk | Odkrywa pola wokół odkrytej liczby, tak jak robi to na niej lewy przycisk |

| Klawisz | Działanie |
|---|---|
| Strzałki, `Home`, `End`, `PgUp`, `PgDn` | Przesuwają kursor |
| `Space`, `Enter` | Odkrywa pole albo pola wokół odkrytej liczby |
| `F`, `Ins` | Flaga, znak zapytania, nic |
| `F2` | Nowa gra |
| `F4` | Rekordy |
| `F5` | Ustawienia |
| `Esc` | Zamyka okno |

Zegar rusza z pierwszym polem i staje, gdy jesteś w innym oknie.

## Najlepsze czasy

Dla każdej planszy przechowywanych jest dziesięć najlepszych czasów. Czas wystarczająco dobry, by trafić na listę, pyta o twoje imię.

## Ustawienia

| Opcja | Działanie |
|---|---|
| Plansza | Początkujący (9 × 9, 10 min), Średniozaawansowany (16 × 16, 40 min), Ekspert (30 × 16, 99 min) albo Własna |
| Szerokość, Wysokość, Miny | Własna plansza: od 5 do 30 pól szerokości, od 5 do 16 wysokości, co najmniej jedna mina i jedno wolne pole |
| Znaki zapytania | Drugie kliknięcie prawym przyciskiem na fladze stawia znak zapytania; wyłączone: usuwa flagę |

OK zaczyna nową grę. Ustawienia są zapisywane w `navigator.ini` w sekcji `[plugin_mines]`.
