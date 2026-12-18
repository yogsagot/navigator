# Odtwarzacz

Wtyczka player odtwarza muzykę w tle podczas pracy: zaznacz utwory lub całe katalogi w panelu i odtwórz je, a małe
okno pokazuje kolejkę. Korzysta z [mpv](https://mpv.io), który musi być zainstalowany (pakiet `mpv`); bez niego
polecenia są wyszarzone i o tym informują.

## Odtwarzanie

`Narzędzia > Wtyczki > Odtwarzaj kolejkę` albo menu prawego przycisku myszy (pod *Wtyczki*) na pliku dźwiękowym lub
katalogu:

| Polecenie | Działanie |
|---|---|
| *Odtwarzaj wybrane* | Odtwarza zaznaczone pliki (lub ten pod kursorem) od razu, zamiast tego, co było w kolejce |
| *Dodaj do kolejki* | Dodaje je za tym, co jest w kolejce; odtwarza je, jeśli nic nie gra |
| *Pokaż odtwarzacz* | Otwiera okno kolejki |
| *Zatrzymaj* | Zatrzymuje odtwarzanie i opróżnia kolejkę |

Katalog jest odtwarzany w całości, ze wszystkim, co zawiera. Listy odtwarzania (`.m3u`, `.pls`, `.cue`) są
odtwarzane tak, jak je ułożono.

## Okno odtwarzacza

Okno pokazuje, co gra, jak daleko doszło odtwarzanie, głośność i kolejkę (`▶` oznacza grany utwór). Zamknięcie okna
nie przerywa muzyki; *Pokaż odtwarzacz* otwiera je ponownie. Klawisze:

| Klawisz | Działanie |
|---|---|
| `Space` | Pauza lub ponowne odtwarzanie |
| `Enter` | Odtwarza utwór pod kursorem |
| `Ctrl+Right` / `Ctrl+Left` | Następny / poprzedni utwór |
| `Right` / `Left` | Przewija do przodu / do tyłu (5 sekund) |
| `Gray +` / `Gray -` | Głośniej / ciszej |
| `Ins` | Dodaje zaznaczenie panelu do kolejki |
| `Del` | Usuwa utwór pod kursorem z kolejki |

To samo jest w menu *Odtwarzacz* okna, a klawisze można zmienić w `Opcje > Konfiguracja > Skróty klawiszowe`.

## Gdy Navigator kończy pracę

Muzyka cichnie. Przy wyłączonym `stop_on_exit` gra dalej, a następny Navigator przejmuje tę samą kolejkę.

## Ustawienia

W `navigator.ini`, w sekcji `[plugin_player]`:

| Ustawienie | Działanie |
|---|---|
| `enter_plays` | `Enter` na pliku dźwiękowym odtwarza go zamiast tego, co mówi `extensions.ini` (początkowo wyłączone) |
| `stop_on_exit` | Muzyka cichnie, gdy Navigator kończy pracę (początkowo włączone) |
| `mpv_options` | Z czym uruchamiany jest mpv (początkowo `--no-video`: tylko dźwięk) |
| `seek_seconds` | Jak daleko przewijają `Left` i `Right` (5) |
