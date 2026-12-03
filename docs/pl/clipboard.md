# Kopiowanie i wklejanie w programie Navigator

Kopiowanie i wklejanie w programie terminalowym jest mniej proste, niż się wydaje. Navigator nie ma własnego okna,
więc nie może rozmawiać ze schowkiem pulpitu bezpośrednio, tak jak robi to edytor graficzny. Ma dwa sposoby, by do
niego dotrzeć:

- **Małe narzędzie schowka** zainstalowane na komputerze (`xclip` lub `xsel` w X11, `wl-clipboard` w Wayland).
  Navigator przekazuje tekst narzędziu, a narzędzie umieszcza go w schowku. To sposób niezawodny.
- **Twój terminal.** Navigator może poprosić terminal, by umieścił tekst w schowku albo go z niego odczytał. Niektóre
  terminale to robią, niektóre najpierw pytają, a niektóre całkowicie ignorują prośbę.

Do tego terminale zatrzymują niektóre klawisze dla siebie, więc klawisz, który kopiuje w jednym terminalu, w innym
może nigdy nie dotrzeć do programu Navigator. Ten przewodnik wyjaśnia, co gdzie działa i jak wszystko ustawić, żeby
po prostu działało.

## Szybki start

1. **Zainstaluj narzędzie schowka.** Sprawdź, jakiego rodzaju sesję pulpitu uruchamiasz:

   ```sh
   echo $XDG_SESSION_TYPE
   ```

   Następnie zainstaluj narzędzie dla niej:

   | Sesja     | Debian, Ubuntu, Mint          | Fedora                         |
   |-----------|-------------------------------|--------------------------------|
   | `x11`     | `sudo apt install xclip`      | `sudo dnf install xclip`       |
   | `wayland` | `sudo apt install wl-clipboard` | `sudo dnf install wl-clipboard` |

   `xsel` działa tak samo dobrze jak `xclip`; wystarczy jedno z nich.

2. **W edytorze używaj Ctrl+C, Ctrl+X i Ctrl+V.** Działają w każdym dotąd sprawdzonym terminalu.

3. **Jeśli używasz programu Ghostty**, dodaj te wiersze do `~/.config/ghostty/config` (lub `config.ghostty`)
   i uruchom Ghostty ponownie:

   ```
   keybind = ctrl+insert=unbind
   keybind = shift+insert=unbind
   ```

To wszystko, czego potrzebuje większość osób. Reszta przewodnika to szczegóły, które za tym stoją. Uruchamiasz
Navigator na serwerze przez ssh? Zobacz [Na zdalnym serwerze przez ssh](#na-zdalnym-serwerze-przez-ssh).

## Klawisze

Klawisze zależą od tego, gdzie w programie Navigator jesteś.

### W edytorze (F4)

| Aby                                        | Naciśnij                            |
|--------------------------------------------|-------------------------------------|
| Skopiować                                  | **Ctrl+C**, Ctrl+Ins lub Ctrl+Alt+C |
| Wyciąć                                     | **Ctrl+X**, Shift+Del lub Ctrl+Alt+X |
| Wkleić                                     | **Ctrl+V**, Shift+Ins lub Ctrl+Alt+V |
| Usunąć zaznaczony blok bez kopiowania go   | Ctrl+Del                            |

Wszystkie cztery są też na początku menu **Edytor** (na pasku menu, gdy edytor jest aktywny).

Kopiowanie i wycinanie działają na zaznaczonym bloku. Aby zaznaczyć blok, przytrzymaj Shift podczas przesuwania
kursora albo przeciągnij myszą.

Są trzy zestawy klawiszy, bo żaden pojedynczy zestaw nie działa wszędzie:

- **Ctrl+Ins / Shift+Del / Shift+Ins** to oryginalne klawisze programu DOS Navigator. Niektóre terminale zatrzymują
  Ctrl+Ins i Shift+Ins dla siebie (zobacz [Uwagi o terminalach](#uwagi-o-terminalach)).
- **Ctrl+C / Ctrl+X / Ctrl+V** to klawisze, których używa każdy inny program.
- **Ctrl+Alt+C / Ctrl+Alt+X / Ctrl+Alt+V** to zestaw zapasowy, na wypadek gdyby terminal lub pulpit zajmował dwa
  pozostałe.

> **Przechodzisz z programu DOS Navigator?** Jego edytor używał Ctrl+C, Ctrl+X i Ctrl+V do Page Down, przesunięcia
> kursora w dół i przełączania wstawiania/zastępowania (klawisze WordStar). Navigator używa ich zamiast tego do
> schowka. PgDn, Down i Ins nadal wykonują te zadania. Pozostałe klawisze WordStar (Ctrl+K…, Ctrl+Q…, Ctrl+E,
> Ctrl+S i tak dalej) też nie są domyślnie przypisane; aby je odzyskać, wczytaj `keybindings_wordstar.ini` z
> Opcje > Konfiguracja > Skróty klawiszowe > Wczytaj, albo `keybindings_dn151.ini`, by dostać także Ctrl+C/X/V
> z DN.

### W polach tekstowych okien dialogowych i w wierszu poleceń

| Aby      | Naciśnij                                                                                                |
|----------|---------------------------------------------------------------------------------------------------------|
| Skopiować | Ctrl+Ins: kopiuje zaznaczenie, a gdy nic nie jest zaznaczone, cały wiersz. Ctrl+C kopiuje zaznaczenie. |
| Wyciąć   | Shift+Del                                                                                               |
| Wkleić   | Shift+Ins lub Ctrl+V                                                                                    |

Aby zaznaczyć tekst w wierszu, przytrzymaj Shift i przesuwaj kursor albo przeciągnij myszą.

W wierszu poleceń pod panelami **Ctrl+E i Ctrl+X przechodzą wstecz i naprzód po historii poleceń**, więc Ctrl+X
nie wycina tam tekstu.

### W konsoli (Ctrl+O)

Zaznacz tekst, przeciągając myszą, albo kliknij dwukrotnie słowo. Następnie:

| Aby       | Naciśnij                                                                        |
|-----------|---------------------------------------------------------------------------------|
| Skopiować | Ctrl+Ins albo Ctrl+C, gdy nie działa żaden program                              |
| Wkleić    | Własny klawisz wklejania terminala (zwykle Ctrl+Shift+V) albo środkowy przycisk |

Gdy w konsoli działa program, Ctrl+C trafia do tego programu (zwykle, by go zatrzymać), jak można się spodziewać.
Wklejany tekst też trafia do działającego programu.

### Inne sposoby kopiowania

- **Kalkulator**: przycisk *Kopiuj* (Klasyczny) i *Kalkulator > Kopiuj* (każdy wygląd) umieszczają wynik w schowku.
- **Przechwytywanie ekranu** (Alt+Shift+Ins): przesuń obszar i zmień jego rozmiar strzałkami i Shift+strzałkami,
  a potem naciśnij Enter, by skopiować tę część ekranu jako tekst -- albo wyciągnij obszar myszą, a zostanie
  skopiowany, gdy puścisz przycisk. Esc lub prawy przycisk myszy wychodzi bez kopiowania.
- **Suma kolumny** (Alt+Ins w edytorze, przy włączonych blokach pionowych): sumuje liczby w zaznaczonej kolumnie
  i umieszcza wynik w schowku.

## Mysz i zaznaczenie podstawowe

W Linuksie są właściwie dwa schowki:

- **schowek**, wypełniany przez kopiowanie i odczytywany przez wklejanie;
- **zaznaczenie podstawowe** (primary selection), wypełniane samym zaznaczeniem tekstu i wklejane środkowym
  przyciskiem myszy.

Navigator trzyma się tej samej konwencji. Gdy przeciągasz myszą po tekście w edytorze, konsoli lub polu tekstowym,
staje się on zaznaczeniem podstawowym, a **kliknięcie środkowym przyciskiem** wkleja zaznaczenie podstawowe.
**Dwukrotne kliknięcie** zaznacza słowo.

Ponieważ Navigator sam używa myszy, własne zaznaczanie myszą terminala jest niedostępne, gdy Navigator działa. Aby
mimo to z niego skorzystać (by zaznaczyć tekst tak, jak robi to terminal, albo dostać się do jego menu pod prawym
przyciskiem), **przytrzymaj Shift** podczas przeciągania lub klikania. Działa to w większości terminali.

## Własne wklejanie terminala

Terminal ma własny klawisz wklejania, zwykle **Ctrl+Shift+V**, i pozycję Paste w swoim menu. To wklejanie wykonuje
terminal: wpisuje schowek pulpitu do programu Navigator tak, jakbyś go napisał. Działa niezależnie od ustawień
programu Navigator i od tego, czy zainstalowano narzędzie schowka.

Dlatego wklejanie tekstu skopiowanego w innym programie może działać dobrze, podczas gdy kopiowanie *z* programu
Navigator nie działa: pierwszy kierunek to zadanie terminala, drugi -- programu Navigator.

## Ustawienie „Schowek systemowy”

**Opcje > Konfiguracja > System > Schowek systemowy**

- **Włączone** (domyślnie): kopiowanie umieszcza tekst w schowku pulpitu, więc inne programy mogą go wkleić,
  a wklejanie odczytuje schowek pulpitu.
- **Wyłączone**: Navigator prowadzi własny, prywatny schowek, jak robił to DOS Navigator. Nic, co skopiujesz, nie
  opuszcza programu Navigator. Własne wklejanie terminala (Ctrl+Shift+V) nadal wprowadza to, co jest w schowku
  pulpitu.

Navigator zawsze przechowuje własną kopię ostatnio skopiowanej rzeczy, niezależnie od tego ustawienia.

## Uwagi o terminalach

Niektóre terminale zatrzymują klawisze dla siebie, zanim Navigator je zobaczy, i różnią się tym, czy pozwalają
programowi korzystać ze schowka.

| Terminal                                  | Zatrzymuje dla siebie                         | Pozwala programowi Navigator korzystać ze schowka | Co zrobić                                     |
|-------------------------------------------|-----------------------------------------------|---------------------------------------------------|-----------------------------------------------|
| **Ghostty**                               | Ctrl+Ins, Shift+Ins, Shift+PgUp/PgDn/Home/End | Kopiowanie: tak. Wklejanie: najpierw pyta         | Odepnij klawisze (poniżej)                    |
| **xfce4-terminal, GNOME Terminal, Tilix** | Ctrl+Ins, Shift+Ins (nie da się zmienić)      | Nie                                               | Zainstaluj narzędzie schowka; używaj Ctrl+C/X/V |
| **PyCharm i inne terminale JetBrains**    | –                                             | Nie                                               | Zainstaluj narzędzie schowka                  |

### Ghostty

Domyślnie Ghostty używa **Ctrl+Ins** do kopiowania własnego zaznaczenia i **Shift+Ins** do wklejania zaznaczenia
podstawowego, więc te klawisze nigdy nie docierają do programu Navigator. Używa też Shift+PgUp, Shift+PgDn,
Shift+Home i Shift+End do przewijania, a edytor potrzebuje ich do zaznaczania tekstu. Dodaj to do pliku
konfiguracyjnego programu Ghostty i uruchom go ponownie (zamknij wszystkie okna; nowa karta nie wystarczy):

```
keybind = ctrl+insert=unbind
keybind = shift+insert=unbind
keybind = shift+page_up=unbind
keybind = shift+page_down=unbind
keybind = shift+home=unbind
keybind = shift+end=unbind
```

W samym Ghostty nadal można kopiować i wklejać klawiszami Ctrl+Shift+C i Ctrl+Shift+V.

Ghostty prosi o zgodę, zanim program może *odczytać* schowek. Jeśli nie masz zainstalowanego narzędzia schowka,
Navigator nie czeka na odpowiedź i zamiast tego wkleja własną ostatnią kopię. Aby pozwolić programowi Navigator
odczytywać schowek bez pytania, dodaj:

```
clipboard-read = allow
```

Aby zobaczyć, które klawisze przypisuje Ghostty, uruchom `ghostty +list-keybinds --default`.

### xfce4-terminal, GNOME Terminal, Tilix

Wszystkie te terminale są zbudowane na tej samej bibliotece (VTE), która sama obsługuje **Ctrl+Ins** (kopiowanie)
i **Shift+Ins** (wklejanie zaznaczenia podstawowego). Nie ma ustawienia, które oddałoby te klawisze, więc używaj
zamiast nich **Ctrl+C / Ctrl+X / Ctrl+V** (albo Ctrl+Alt+C / X / V).

Ignorują też prośby programów o dostęp do schowka, więc do kopiowania z programu Navigator **narzędzie schowka jest
niezbędne**.

W **xfce4-terminal** otwórz też *Edit > Preferences > Advanced* i włącz **Disable all menu access keys** oraz
**Disable menu shortcut key**. W przeciwnym razie terminal otwiera własne menu na Alt+E, Alt+F, Alt+V, Alt+T,
Alt+B, Alt+H i F10, których używa Navigator. Nie ma to nic wspólnego ze schowkiem, ale to następna rzecz, na którą
byś trafił.

### PyCharm i inne IDE JetBrains

Wbudowany terminal ignoruje prośby programów o dostęp do schowka, więc zainstaluj narzędzie schowka. Przy
wyłączonym *Schowek systemowy* kopiowanie i wklejanie wewnątrz programu Navigator działa bez niego.

## Bez narzędzia schowka

Navigator działa także bez zainstalowanego narzędzia schowka:

- Kopiowanie i wklejanie **wewnątrz programu Navigator** działa. Gdy schowka pulpitu nie da się odczytać, Navigator
  wkleja własną ostatnią kopię. Za pierwszym razem komunikat proponuje zainstalowanie narzędzia schowka.
- Kopiowanie **z programu Navigator** do innych programów działa tylko wtedy, gdy terminal przyjmuje prośbę (Ghostty
  tak; xfce4-terminal, GNOME Terminal i PyCharm nie).
- Wklejanie **do programu Navigator** z innych programów zawsze działa własnym klawiszem wklejania terminala
  (Ctrl+Shift+V).

Haczyk polega na tym, że wklejanie w programie Navigator może wtedy wkleić to, co *ostatnio skopiowano w programie
Navigator*, a nie to, co skopiowano później w innym programie.

## Na zdalnym serwerze przez ssh

Gdy uruchamiasz Navigator na innej maszynie przez ssh, Navigator działa *tam*, ale schowek, którego chcesz użyć, jest
na *twoim* komputerze. Narzędzie schowka na serwerze samo nie pomoże: serwer nie ma pulpitu, więc `xclip` nie ma tam
gdzie umieścić tekstu. Są trzy sposoby na pokonanie tej przepaści i można używać więcej niż jednego.

**Kopiowanie i wklejanie wewnątrz programu Navigator działa zawsze**, cokolwiek ustawisz. Gdy schowek na twoim
komputerze jest nieosiągalny, Navigator wkleja własną ostatnią kopię.

### Wklejanie do środka: klawisz wklejania terminala

Własne wklejanie terminala (zwykle **Ctrl+Shift+V** albo jego menu) wpisuje lokalny schowek do sesji ssh. Nie
wymaga konfiguracji i jest najszybszym sposobem, by wprowadzić tekst z komputera, bo nic nie musi wędrować z powrotem,
by go pobrać. Klawisze wklejania programu Navigator są potrzebne tylko dla tekstu skopiowanego w programie Navigator.

### Kopiowanie na zewnątrz: terminal (OSC 52)

Navigator prosi lokalny terminal, by umieścił skopiowany tekst w twoim schowku, używając funkcji terminala zwanej
OSC 52. Prośba wędruje połączeniem ssh jak każde inne wyjście, więc nie wymaga niczego na serwerze. To, czy działa,
zależy od **lokalnego** terminala:

| Terminal                                  | Kopiowanie na zewnątrz                           |
|-------------------------------------------|--------------------------------------------------|
| Ghostty, WezTerm, foot                    | Działa                                           |
| kitty                                     | Działa (`clipboard_control` musi zezwalać na `write-clipboard`, jak domyślnie) |
| Alacritty                                 | Działa (`osc52` w `[terminal]` nie może być `Disabled`) |
| xfce4-terminal, GNOME Terminal, Tilix     | Nieobsługiwane; użyj przekazywania X11 (poniżej) |
| PyCharm i inne terminale JetBrains        | Nieobsługiwane                                   |

Aby sprawdzić terminal bez programu Navigator, uruchom to na serwerze, a potem wklej na swoim komputerze:

```sh
printf '\e]52;c;%s\a' "$(printf hello | base64)"
```

Jeśli dotrze `hello`, kopiowanie z programu Navigator też działa. Jeśli nie, terminal ignoruje OSC 52.

OSC 52 potrafi też *odczytać* schowek, ale większość terminali odmawia lub najpierw pyta, więc do wklejania używaj
klawisza wklejania terminala.

### W obie strony: przekazywanie X11

ssh potrafi przenosić połączenia X11 z serwera z powrotem do twojego komputera. Serwer dostaje wtedy `DISPLAY`
prowadzący do twojego pulpitu, a narzędzie schowka programu Navigator na serwerze sięga do **twojego** schowka,
zarówno przy kopiowaniu, jak i przy wklejaniu, niezależnie od tego, co obsługuje terminal.

Potrzebujesz:

- **Na swoim komputerze**: serwera X. Ma go każdy pulpit X11; w Wayland robi to XWayland, który dzieli schowek
  z programami Wayland.
- **Na serwerze**: `xclip` (lub `xsel`) i `xauth` (`sudo apt install xclip xauth` albo `sudo dnf install xclip
  xorg-x11-xauth`) oraz `X11Forwarding yes` w `/etc/ssh/sshd_config`, co większość dystrybucji ustawia już
  domyślnie. Sprawdź poleceniem `sudo sshd -T | grep -i x11forwarding`.

Następnie połącz się z **`-Y`**:

```sh
ssh -Y user@server
```

Za pierwszym razem może się pojawić `/usr/bin/xauth: file /home/user/.Xauthority does not exist`. To nieszkodliwe:
`xauth` tworzy plik i komunikat już nie wraca. Aby sprawdzić, czy to działa:

```sh
echo $DISPLAY                            # something like localhost:10.0
echo hello | xclip -selection clipboard  # then paste on your computer
```

Uruchom Navigator z tej samej sesji, z włączonym *Schowek systemowy*. Aby przekazywać X11 przy każdym połączeniu
z tym serwerem, dodaj to do `~/.ssh/config` na swoim komputerze:

```
Host server
    ForwardX11 yes
    ForwardX11Trusted yes
```

Warto wiedzieć:

- **Bezpieczeństwo.** `-Y` powierza serwerowi twoją sesję X: działający na nim program albo każdy, kto ma tam roota,
  może czytać twoje naciśnięcia klawiszy, twój ekran i twój schowek, dopóki jesteś połączony. Używaj tego tylko
  z zaufanymi serwerami. Zwykłe `-X` ogranicza serwer, ale to ograniczenie może też uniemożliwić `xclip` odczyt
  twojego schowka, więc wklejanie może nie działać.
- **Wklejanie ma krótkie opóźnienie.** Każde wklejenie w programie Navigator uruchamia `xclip` na serwerze, który
  pobiera twój schowek przez sieć. Kilkaset milisekund przez internet to normalne. Klawisz wklejania terminala omija
  tę podróż w obie strony. Jeśli pobieranie trwa dłużej niż 2 sekundy, Navigator rezygnuje i wkleja własną ostatnią
  kopię.
- **Kopia może zniknąć po rozłączeniu.** `xclip` udostępnia skopiowany tekst z serwera, więc jeśli będzie potrzebny
  później, wklej go gdzieś na swoim komputerze przed wylogowaniem.

### W tmux lub screen

W **tmux** pozwól, by tmux przekazywał prośby kopiowania OSC 52 do terminala, dodając to do `~/.tmux.conf`:

```
set -g set-clipboard on
```

Przekazywanie X11 działa w tmux, o ile sesję tmux uruchomiono z sesji ssh z przekazywaniem. Sesja utworzona
wcześniej albo ponownie dołączona z nowego połączenia zachowuje stary `DISPLAY`. Uruchom tam `export DISPLAY=...`
z nową wartością albo uruchom Navigator w nowym oknie tmux.

Jeśli terminal przy kopiowaniu wypisuje śmieci, możesz wyłączyć drogę przez terminal, uruchamiając Navigator
poleceniem `NAVKIT_CLIPBOARD=off nav`.

## Rozwiązywanie problemów

**Kopiowanie nic nie robi albo tekst nie dociera do innych programów.**
Nie zainstalowano narzędzia schowka, a terminal ignoruje prośbę programu Navigator. Zainstaluj `xclip` lub
`wl-clipboard` (zobacz [Szybki start](#szybki-start)).

**Wklejanie wkleja stary tekst, a nie to, co właśnie skopiowałem w innym programie.**
Navigator nie mógł odczytać schowka pulpitu i użył własnej ostatniej kopii. Zainstaluj narzędzie schowka. W Ghostty
możesz też ustawić `clipboard-read = allow`. Do tego czasu używaj klawisza wklejania terminala (Ctrl+Shift+V).

**Shift+Ins wkleja co innego niż Ctrl+V.**
Terminal przechwycił Shift+Ins i zamiast schowka wkleił *zaznaczenie podstawowe* (ostatni tekst zaznaczony
gdziekolwiek). W Ghostty odepnij ten klawisz, jak pokazano wyżej. W xfce4-terminal i GNOME Terminal używaj Ctrl+V.

**Klawisz w ogóle nic nie robi.**
Prawdopodobnie zatrzymuje go terminal lub pulpit. Z kopii źródeł programu Navigator możesz zobaczyć, co naprawdę
dociera:

```sh
./venv/bin/python tools/keyprobe.py
```

Naciśnij klawisz. Jeśli nic się nie wypisze, terminal go zatrzymał. Naciśnij dwa razy `q`, by wyjść. Użyj innego
z wymienionych wyżej klawiszy albo przypisz własny (następna sekcja).

**Przez ssh skopiowany tekst nigdy nie dociera do mojego komputera.**
Serwer nie ma pulpitu, a lokalny terminal ignoruje OSC 52. Użyj przekazywania X11 (`ssh -Y`) albo terminala, który
obsługuje OSC 52; zobacz [Na zdalnym serwerze przez ssh](#na-zdalnym-serwerze-przez-ssh).

**Przez ssh wklejanie chwilę trwa.**
Przy przekazywaniu X11 każde wklejenie pobiera twój schowek przez sieć. Do tekstu z komputera używaj klawisza
wklejania terminala (Ctrl+Shift+V); nie potrzebuje on podróży w obie strony.

**W jednym terminalu działa, a w innym nie.**
Tak ma być. Sprawdź ten terminal w [Uwagach o terminalach](#uwagi-o-terminalach).

## Zmiana klawiszy

Każdy klawisz można zmienić w **Opcje > Konfiguracja > Skróty klawiszowe** albo w
`~/.config/navigator/keybindings.ini`. Polecenie może mieć kilka klawiszy, rozdzielonych przecinkami:

```ini
clipboard_cut = shift+delete, ctrl+x, ctrl+alt+x
clipboard_copy = ctrl+insert, ctrl+c, ctrl+alt+c
clipboard_paste = shift+insert, ctrl+v, ctrl+alt+v
```

W tym samym miejscu klawisz może należeć tylko do jednego polecenia. Aby w edytorze dać Ctrl+C czemuś innemu,
najpierw odbierz go poleceniu `clipboard_copy`.

Navigator zapisuje plik ze wszystkimi wartościami domyślnymi przy pierwszym uruchomieniu i zachowuje to, co w nim
zapisano. Jeśli plik jest starszy niż zmiana wartości domyślnych, zachowuje twoje stare klawisze. Wybierz polecenie
w oknie Skróty klawiszowe i naciśnij **Domyślne**, by przyjąć nowe.
