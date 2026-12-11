# Klient IRC

![Okno sieci IRC: karta jej statusu, karty każdego kanału i każdej rozmowy prywatnej, linie kanału z listą jego uczestników obok i wiersz do pisania](shots/irc-channel.svg)

Klient IRC rozmawia na IRC tak jak mIRC: okno dla każdej sieci, w nim karta statusu sieci i po karcie dla każdego
kanału i każdej *rozmowy prywatnej*. Uczestnicy kanału są wymienieni obok jego linii, a to, co zostanie
wpisane w wierszu na dole, jest mówione na pokazanej karcie albo wykonywane, gdy jest to `/command`.
*Narzędzia > Wtyczki > Klient IRC* zawiera:

| Pozycja | Co robi |
|---|---|
| *Połącz...* | Zapisana sieć albo wpisany serwer (`irc.example.net`, `irc.example.net:6667`, `irc.example.net:+6697`) z nickiem, który ma zostać zajęty |
| *Sieci...* | Zapisane sieci: ich serwery, nicki, hasła i kanały, do których dołączają |
| *Przesyłanie* | Pliki odebrane i wysłane przez DCC: ile każdego przesłano albo jak się skończyło |

Sieć już otwarta zostaje wysunięta na wierzch, a nie otwarta ponownie. Z serwerem wpisanym bez portu klient łączy się
przez TLS na 6697; `+` przed portem żąda na nim TLS, a 6697 i 7000 mają go zawsze.

## Okno IRC

Karty są w górnym wierszu: najpierw status sieci, potem kanały i rozmowy prywatne w kolejności otwarcia. Karta, w
której pojawiło się coś nowego, jest oznaczona; kanał, w którym klienta już nie ma, jest pokazany w nawiasach. Wiersz
pod kartami to temat kanału, a na karcie statusu serwer i jego opóźnienie.

| Klawisz | Co robi |
|---|---|
| `Enter` | Powiedz to, co wpisano, albo wykonaj `/command` |
| `Up`, `Down` | To, co wpisywano wcześniej na tej karcie |
| `Tab` | Uzupełnij słowo przed kursorem: nick (najpierw ci, którzy mówili ostatnio; na początku wiersza z dopisanym `: `), `#channel` albo `/command`. Kolejny `Tab` proponuje następne |
| `PgUp`, `PgDn` | Przewijaj linie; po przewinięciu w górę to, co przychodzi, jest liczone w prawym dolnym rogu |
| `Ctrl+End` | Z powrotem do najnowszej linii |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Następna karta, poprzednia |
| `Alt+1`...`Alt+9` | Karta o tym numerze |
| `Ctrl+W` | Zamknij kartę: kanał zostaje opuszczony, rozmowa prywatna zapomniana; na karcie statusu zamyka okno |

Każda karta pamięta, co było w niej napisane do połowy. Menu okna *IRC* zawiera *Dołącz do kanału...*, *Rozmowa
prywatna...*, *Nick...*, *Nieobecny*, *Lista kanałów*, karty, *Rozmowa z nickiem* i *Whois nicka* dla nicka pod
kursorem listy, *Połącz ponownie*, *Rozłącz* i *Zamknij*; `Enter` na nicku w liście otwiera z nim rozmowę prywatną.
Zamknięcie połączonego okna najpierw pyta, a potem opuszcza sieć z komunikatem wyjścia.

Wiersz niezaczynający się od `/` jest mówiony na karcie. Poniższe polecenia są własnymi poleceniami klienta; każde
inne jest wysyłane do serwera tak, jak zostało wpisane (`/knock #channel` to `KNOCK #channel`), a `//text` mówi tekst
razem z ukośnikiem.

| Polecenie | Co robi |
|---|---|
| `/join #channel [key]` | Dołącz do kanału (`#` można pominąć); kilka po przecinku |
| `/part [#channel] [reason]` | Opuść kanał |
| `/msg nick text`, `/query nick [text]` | Powiedz coś prywatnie; `/query` otwiera jej kartę |
| `/me text` | Akcja: *\* me macha* |
| `/notice target text`, `/ctcp nick command` | Powiadomienie (notice), zapytanie CTCP (`VERSION`, `PING`, `TIME`) |
| `/nick newnick` | Zmień nick |
| `/topic [text]` | Pokaż lub ustaw temat kanału |
| `/kick nick [reason]`, `/ban nick`, `/kb nick [reason]` | Wyrzuć, zbanuj (z nicka robi się `nick!*@*`), jedno i drugie |
| `/op`, `/deop`, `/voice`, `/devoice nick...` | Nadaj lub odbierz `@` i `+` |
| `/mode [target] modes`, `/invite nick [#channel]` | Tryby; zaproszenie |
| `/whois nick`, `/names [#channel]`, `/list [mask]` | Kim ktoś jest; kto jest na kanale; kanały serwera |
| `/away [text]`, `/back` | Nieobecność z komunikatem i powrót |
| `/dcc send nick [file]`, `/dcc chat nick` | Wysłanie pliku, propozycja czatu (zob. *DCC* niżej) |
| `/clear`, `/close` | Wyczyść kartę (tutaj, nie jej dziennik); zamknij ją |
| `/quit [reason]` | Opuść sieć; okno zostaje |
| `/raw line` | Wyślij wiersz do serwera bez zmian |

Pogrubienie i kolory wysłane przez innych są pokazywane tak, jak pokazuje je mIRC (ustawienie *Kolory mIRC* je
wyłącza). Aby je wysłać, wpisz `%B` dla pogrubienia, `%C` i numer koloru dla koloru (`%C4red`), `%I` kursywę, `%U`
podkreślenie, `%R` odwrócenie, `%O`, by zakończyć je wszystkie, i `%%` dla znaku procentu: `Ctrl+B` i `Ctrl+K` to
własne klawisze Navigatora.

Linia wymieniająca twój nick albo jedno ze *Słów podświetlenia* to podświetlenie: jest tak malowana, jej karta jest
oznaczana, dzwoni dzwonek terminala, a gdy terminal nie jest na wierzchu, mówi o tym powiadomienie pulpitu.
Wiadomość prywatna liczy się jako podświetlenie.

## Sieci

*Sieci...* wymienia zapisane sieci, przechowywane w `networks.toml` w katalogu danych wtyczki
(`~/.local/share/navigator/plugin-data/irc/`). *Dodaj...* i *Edytuj...* otwierają jedną sieć:

- *Serwery*: próbowane po kolei, rozdzielone przecinkiem, zapisane tak, jak przyjmuje je *Połącz...*.
- *Nick* i *Nicki zapasowe*: zajmowany nick i te próbowane, gdy jest zajęty (potem nick z dopisanym `_`). Gdy pole
  jest puste, nick pochodzi z ustawienia *Nick*.
- *Nazwa użytkownika*, *Prawdziwe imię*: to, co pokazuje `WHOIS`.
- *SASL*: logowanie do usług sieci przed dołączeniem gdziekolwiek -- *PLAIN* z *Kontem* (inaczej nickiem) i jego
  hasłem albo *EXTERNAL* z *Certyfikatem* klienta (plik PEM z kluczem, który przedstawia też TLS).
- Hasła *Serwera*, *SASL* i *NickServ*: przechowywane w pęku kluczy pulpitu, nigdy w pliku. Bez pęku kluczy nic nie
  jest przechowywane, a o hasła SASL i NickServ klient pyta przy łączeniu z siecią.
- *Autodołączanie*: kanały, do których klient dołącza po połączeniu, rozdzielone przecinkiem; `#channel key` dla
  kanału z kluczem.
- *Polecenia*: wpisywane po połączeniu, przed dołączeniem: `/mode me +x; /msg HostServ ON`, rozdzielone `;`.
- *Identyfikuj w NickServ*: `IDENTIFY` wysyłane do NickServ po połączeniu, dla sieci bez SASL.
- *Łącz przy starcie*: łączenie przy starcie Navigatora (przy włączonym ustawieniu *Łącz przy starcie*).

Zerwane połączenie jest nawiązywane ponownie po czasie, który za każdym razem rośnie, a kanały, do których klient
należał, są dołączane ponownie. Serwer milczący przez dwie minuty jest pytany, czy jest; gdy milczy kolejne dwie
minuty, zostaje opuszczony i klient łączy się ponownie. To, co jest wysyłane, wychodzi w tempie serwera, więc długie
wklejenie nie jest brane za flood.

*Opcje > Zapisz pulpit* zachowuje okno każdej sieci i jego karty: wczytanie pulpitu łączy ponownie i ponownie
dołącza do kanałów.

## Dzienniki

Linie każdej karty są zapisywane do `logs/NETWORK/TAB/YYYY-MM-DD.log` w katalogu danych wtyczki, jako zwykły tekst
po linii -- `12:00:05 <ada> morning all` --, który pokazuje `F3`. Gdy karta otwiera się ponownie, jej ostatnie linie
są odczytywane z dzienników, nad linią *Linie z dziennika*. *Dziennik każdej karty* wyłącza dzienniki.

## DCC

DCC przesyła pliki i czaty bezpośrednio między dwoma klientami, z pominięciem serwera.

- O oferowany plik klient pyta, podając jego nazwę i rozmiar. Przyjęty trafia do *Katalogu pobierania* -- inaczej
  do katalogu pobierania pulpitu, inaczej do `downloads` w katalogu danych wtyczki --, pod własną nazwą, gdy plik o
  tej nazwie już tam jest; gdy jest tam krótszy plik o tej nazwie, klient prosi o jego resztę.
- `/dcc send nick file` albo *Wyślij przez IRC DCC...* w menu kontekstowym pliku w panelu oferuje plik;
  `/dcc send nick` bez pliku pyta, który, najpierw proponując plik pod kursorem panelu.
- `/dcc chat nick` albo zaoferowany i przyjęty czat otwiera kartę o nazwie `=nick`, gdzie to, co wpisano, idzie
  prosto do rozmówcy.
- *Przesyłanie* wymienia każde przesyłanie: odebrane (`<-`) lub wysłane (`->`), ile z niego, jak szybko albo jak się
  skończyło. `Del` anuluje to pod kursorem.

Za routerem drugi klient musi móc dotrzeć do tego: ustaw *Porty DCC* (`5000-5010`) i przekieruj je na ten komputer,
a *Adres DCC* na adres widziany z zewnątrz.

## Ustawienia

*Opcje > Ustawienia > Klient IRC* zawiera domyślny *Nick* i *Prawdziwe imię*, *Komunikat wyjścia*, *Słowa
podświetlenia* (rozdzielone przecinkiem), sposób pokazywania czasu każdej linii (*Format czasu*, np. `%H:%M`; puste —
bez czasu), ile linii zachowuje każda karta oraz przełączniki: *Kolory mIRC*, *Dzwonek przy podświetleniu*,
*Powiadamiaj przy podświetleniu*, *Dziennik każdej karty* i *Łącz przy starcie*; a także dla DCC *Katalog
pobierania*, *Porty DCC* i *Adres DCC*.
