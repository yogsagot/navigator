# Serwery języka

Serwer języka to program, który rozumie jeden język -- Python, C, Rust, Go, TypeScript i inne -- i mówi, co jest nie
tak z tekstem w trakcie jego pisania. Gdy *Edytor > Opcje > Serwer języka* jest włączone, edytor otwiera tekst na
serwerze dla danego rodzaju pliku, wysyła mu to, co piszesz, i podkreśla to, co zgłasza serwer. Przy włączonych
*Numery wierszy* znak obok numeru pokazuje wiersz: z błędem, ostrzeżeniem lub uwagą.

Serwer zna też nazwy w tekście: gdzie każda jest zdefiniowana, gdzie jest używana i czym jest.

| Klawisz | Co robi |
|---|---|
| `Alt+Down` | Przechodzi do następnego problemu, po ostatnim znów do pierwszego; jego komunikat pojawia się przy okazji |
| `Alt+Up` | Przechodzi do poprzedniego |
| `F12` | Przechodzi tam, gdzie zdefiniowano nazwę pod kursorem, otwierając jej plik, jeśli jest to inny plik -- w projekcie (wtyczka *projects*) w karcie okna projektu; kilka miejsc jest proponowanych w oknie |
| `Shift+F12` | Każde miejsce, w którym używana jest nazwa pod kursorem, w oknie; wybierz jedno, by tam przejść |
| `Ctrl+Alt+Left` | Wraca tam, skąd wykonano ostatnie `F12` lub przejście do odwołania; ponownie -- do wcześniejszego |
| `Ctrl+Shift+I` | To, co serwer mówi o nazwie pod kursorem -- jej typ, dokumentację -- obok niej, do następnego klawisza |
| `Ctrl+Space` | Nazwy, które mogą stać w miejscu kursora, w oknie pod nim; pisanie zawęża listę, `Enter` wstawia wybraną w miejsce zaczętej nazwy. Jedyna pasująca wchodzi od razu |
| `Ctrl+Shift+Space` | Wywołanie, w którym jest kursor: jego parametry, z wyróżnionym tym, który właśnie się wpisuje |
| `Ctrl+Alt+L` | Układa tekst tak, jak robi to serwer: wcięcia, odstępy, podziały wierszy. Przy zaznaczonym bloku tylko jego wiersze, jeśli serwer to potrafi |
| `Shift+F6` | Zmienia nazwę pod kursorem: pyta o nową nazwę, a potem zmienia ją wszędzie, gdzie jest używana |
| `Alt+Enter` | To, co serwer proponuje tu zrobić -- naprawić problem pod kursorem, uporządkować importy -- w oknie; wybierz jedną pozycję, by ją wykonać |

To, co te polecenia zmieniają, zmienia się w edytorze, nigdy wprost na dysku: plik, którego dotyczy zmiana, a który
nie jest otwarty, otwiera się we własnym oknie z tekstem zmienionym i niezapisanym, więc można go obejrzeć
i zapisać -- albo tam cofnąć zmianę, jeden krok dla każdego pliku. Uzupełnienie, które wymaga importu, przynosi go ze sobą,
w tym samym kroku cofania.

Część z tego pojawia się sama w trakcie pisania: po `.` otwiera się okno nazw, a po `(` parametry wywołania pojawiają
się obok kursora i podążają za tobą od jednego do następnego, gdy wpisujesz przecinki -- o tym, które znaki to robią,
decyduje serwer.

Wszystkie są w *Edytor > Serwer języka* oraz, po kliknięciu prawym przyciskiem w tekście, w *Narzędzia serwera
języka*, razem z *Problemy* (`Ctrl+Alt+P`), które wypisuje każdy problem w oknie, by wybrać jeden z nich.
Zatrzymanie myszy na podkreślonym słowie też pokazuje jego komunikat. `Ctrl+Shift+I` i `Ctrl+Shift+Space` docierają
do programu Navigator tylko w terminalu, który obsługuje protokół klawiatury kitty; gdzie indziej używaj menu.

Dla nowego edytora opcja jest wyłączona; *Serwer języka* w *Opcje > Ustawienia > Serwer języka* włącza ją dla
każdego. To, który serwer działa dla którego pliku, ustala `lsp.ini` obok `navigator.ini`, który otwiera *Opcje >
Plik serwerów języka*:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Każda sekcja to [maska plików](../panels.md#maski-plików); pierwsza, która pasuje do pliku, wybiera serwer.
- `command` to wiersz poleceń serwera. Puste albo `none` oznacza brak serwera dla tych plików.
- `language` to nazwa języka, pod jaką znają go serwery.
- `roots` podaje pliki lub foldery, które wyznaczają główny folder projektu, szukane od folderu pliku w górę. Serwer
  jest uruchamiany raz dla każdego projektu, wspólny dla wszystkich jego plików, i zatrzymywany minutę po zamknięciu
  ostatniego pliku.

Plik wymienia typowe serwery: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` i `jdtls`. Nie są częścią programu Navigator: zainstaluj te, których
chcesz. O serwerze, który nie jest zainstalowany, informuje się raz, gdy plik po raz pierwszy go potrzebuje. Na
serwerze otwierane są tylko pliki na dysku; plik na napędzie zdalnym lub w archiwum jest edytowany jak dotąd.
