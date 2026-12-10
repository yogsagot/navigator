# Uruchamianie Navigatora

Polecenie to `nav`:

```sh
nav [LEFT] [RIGHT] [options]
```

`LEFT` i `RIGHT` to katalogi, w których otwierają się oba panele. Przy jednym z nich oba panele otwierają się w
tym katalogu; bez żadnego oba otwierają się w katalogu bieżącym. Każdy może być adresem miejsca innego niż dysk,
na przykład `sftp://user@host/dir` lub `trash:///`, albo adresem dodanym przez [wtyczkę](plugins.md), jak `ftp://host/`; zob.
[Miejsca inne niż dysk](drives.md).

Opcja podana w wierszu poleceń obowiązuje tylko w danej sesji. Ma pierwszeństwo przed
[ustawieniami](settings.md) i nigdy nie jest do nich zapisywana.

## Pliki i miejsca

| Opcja | Działanie |
|---|---|
| `-e FILE`, `--edit FILE` | Otwiera plik w [edytorze](editor.md) przy starcie. Można ją podać kilka razy, by otworzyć więcej plików. Plik o nazwie, która jeszcze nie istnieje, zostanie utworzony przy zapisie |
| `--config PATH` | Odczytuje i zapisuje ustawienia w innym pliku niż `~/.config/navigator/navigator.ini` |
| `--database PATH` | Przechowuje historie i zakładki w innym pliku niż `~/.local/state/navigator/navigator.db` |
| `--version` | Wypisuje wersję i to, która kopia Navigatora jest zainstalowana, po czym kończy działanie |

Pliki leżące obok `navigator.ini` -- [menu użytkownika i powiązania plików](user-menu.md), skróty klawiszowe,
palety -- nie przenoszą się razem z `--config`: pozostają w `~/.config/navigator`.

## Kolory i znaki

| Opcja | Działanie |
|---|---|
| `--theme NAME` | Używa innego schematu kolorów |
| `--list-themes` | Wypisuje nazwy schematów kolorów i kończy działanie |
| `--palette dos` | Pokazuje każdy kolor tak, jak pokazywała go karta VGA w DOS Navigatorze, niezależnie od schematu kolorów terminala |
| `--palette terminal` | Pozostawia szesnaście kolorów własnemu schematowi kolorów terminala |
| `--reprogram-palette` | Na czas działania Navigatora ustawia szesnaście kolorów terminala na kolory DOS-a, dla terminala, któremu nie da się nadać kolorów w inny sposób |
| `--colors DEPTH` | Ile kolorów pokazuje terminal: `mono`, `8`, `16`, `256` lub `truecolor`. `auto` kieruje się zmiennymi `$COLORTERM` i `$TERM` |
| `--glyphs SET` | Które znaki rysuje czcionka terminala: `ascii` rysuje ramki znakami `+` i `-`, `unicode` rysuje ramki, `nerd` dodaje ikonę obok każdej nazwy pliku dla czcionki Nerd Font. `auto` zgaduje |
| `--marks LOOK` | Wygląd pól wyboru i przycisków opcji: `dos` to `[X]` i `(•)`, `brackets` to `[✓]` i `(●)`, `boxes` nie ma nawiasów |
| `--charset NAME` | Zestaw znaków terminala, który nie używa UTF-8, na przykład `koi8-r`, `cp866` lub `iso8859-2`. Bez tej opcji używany jest zestaw z ustawień regionalnych (locale) |
| `--graphics HOW` | Jak podgląd rysuje obraz: `kitty`, `sixel` albo `none`, by pokazać jego bajty. Bez tej opcji pytany jest terminal |
| `--no-dim-modal` | Pozostawia to, co jest za oknem dialogowym, w pełnych kolorach zamiast przygaszonych; `--dim-modal` włącza przygaszanie z powrotem |

Więcej o motywach w rozdziale [Klawisze i kolory](customizing.md#kolory).

## Język i kierunek

| Opcja | Działanie |
|---|---|
| `--language CODE` | Język napisów i komunikatów, na przykład `lv`, `ru`, `ja` lub `en`. Bez tej opcji używany jest *Język* z ustawień, a w razie jego braku `$LANG` |
| `--direction auto` | Odbija ekran lustrzanie, gdy język jest pisany od prawej do lewej, jak hebrajski czy arabski. Bez tej opcji używany jest *Kierunek tekstu* z ustawień, który początkowo ma tę wartość |
| `--direction rtl` | Odbija ekran lustrzanie niezależnie od języka, tak by czytało się go od prawej do lewej |
| `--direction ltr` | Nigdy nie odbija ekranu |
| `--bidi app` | Navigator sam układa tekst pisany od prawej do lewej przed jego wysłaniem. Bez tej opcji terminal jest rozpoznawany i wybierany jest właściwy sposób |
| `--bidi words` | Każdy wyraz pisany od prawej do lewej jest wysyłany odwrócony, dla terminala takiego jak kitty, który odwraca go ponownie |

Te same wybory są na stronie [Interfejs](settings.md#interfejs) ustawień.

## Gdy coś pójdzie nie tak

| Opcja | Działanie |
|---|---|
| `--on-error dialog` | Nieoczekiwany błąd pokazuje okno ze szczegółami i można kontynuować pracę |
| `--on-error crash` | Nieoczekiwany błąd kończy Navigatora i wypisuje szczegóły |

W obu przypadkach błąd jest dopisywany do `errors.log` obok bazy danych: w `~/.local/state/navigator` albo w
katalogu wskazanym przez `--database`. Strona [System](settings.md#system) ustawień ma ten sam wybór.

## Wewnątrz Navigatora

Wpisanie `nav` we własnym wierszu poleceń Navigatora nie uruchamia drugiej kopii: pojawia się komunikat, że
Navigator już działa i że `Ctrl+O` do niego wraca.
