# Klient API

![Żądanie w kliencie API: metoda i URL, środowisko, strony żądania i JSON otrzymany w odpowiedzi](shots/api-request.svg)

Klient API wysyła żądania HTTP i pokazuje, co wraca, tak jak Postman i Bruno. Żądania przechowuje tak jak Bruno:
**kolekcja** to folder z plikiem `bruno.json`, a każde żądanie to plik tekstowy `.bru` w nim, więc kolekcję można
przeglądać w panelu, trzymać w git i otwierać także w Bruno.

`Enter` na pliku `.bru` otwiera żądanie w jego oknie. Reszta jest w *Narzędzia > Wtyczki > Klient API*:

| Pozycja | Co robi |
|---|---|
| *Nowe żądanie...* | Żądanie w katalogu panelu, o nazwie podanej w okienku. Katalog spoza kolekcji staje się kolekcją |
| *Importuj cURL...* | Wklejone polecenie `curl`, otwarte jako nowe żądanie |
| *Importuj Postman...* | Kolekcja Postmana (v2.1) zamieniona na kolekcję w nowym folderze katalogu panelu |
| *Importuj OpenAPI...* | Dokument OpenAPI 3 (JSON lub YAML) zamieniony na kolekcję: żądanie dla każdej operacji, folder dla każdego tagu, środowisko dla każdego serwera |
| *Środowiska...* | Środowiska kolekcji, w której jest panel |
| *Historia...* | Co zostało wysłane, od najnowszych |

## Okno żądania

W górnym wierszu są metoda, URL i *Wyślij*; w wierszu pod nim **środowisko**, z którego wypełniane są
`{{variables}}` żądania. Pod nimi są strony żądania:

- *Parametry*: zapytanie. Podąża za URL-em, a URL za nim.
- *Nagłówki*: własne nagłówki żądania. Nagłówki jego folderów i kolekcji (`folder.bru`, `collection.bru`) są
  dodawane przy wysyłaniu, a własne nagłówki żądania mają pierwszeństwo.
- *Treść*: jej rodzaj -- brak, JSON, tekst, XML, formularz kodowany w URL albo formularz multipart -- i jej tekst w
  edytorze lub jej pola. Pole formularza multipart o wartości `@file(path)` wysyła ten plik.
- *Uwierzytelnianie*: brak, *inherit* (folderu lub kolekcji), Basic, Bearer, klucz API w nagłówku lub w zapytaniu
  albo poświadczenia klienta OAuth2, których token jest pobierany raz i przechowywany, dopóki nie wygaśnie.
- *Zmienne*: własne zmienne żądania.

Na stronie z wierszami `Ins` dodaje wiersz, `Enter` go edytuje, `Del` usuwa, a `Space` przełącza go między
wysyłanym a przechowywanym, ale niewysyłanym, tak jak przyciski obok listy.

Pod stronami jest to, co wróciło: status, czas trwania i rozmiar, potem treść -- JSON z wcięciami i kolorami,
Markdown i HTML tak, jak pokazuje je `F3` -- oraz nagłówki. Zmienna, której nic nie ustawia, jest wymieniona obok
środowiska i wysyłana tak, jak jest zapisana.

| Klawisz | Co robi |
|---|---|
| `Ctrl+Enter` | Wysyła żądanie. *Żądanie > Zatrzymaj* je zatrzymuje |
| `F2` | Zapisuje żądanie do jego pliku `.bru`. Żądanie nigdy niezapisane pyta o nazwę |
| `F3` | Treść odpowiedzi w oknie podglądu |
| `Shift+F3` | Treść JSON jako drzewo danych `F3` |
| `Shift+F2` | Zapisuje treść odpowiedzi do pliku |

*Żądanie > Kopiuj jako cURL* umieszcza żądanie w schowku jako polecenie `curl`, z wypełnionymi zmiennymi i dodanym
uwierzytelnianiem. Zapis zachowuje to, czego okno nie pokazuje: kolekcja utworzona w Bruno zachowuje swoje skrypty i
testy, których klient API nie uruchamia.

## Zmienne i środowiska

`{{name}}` w URL-u, nagłówku, polu lub treści jest wypełniane przy wysyłaniu żądania z pierwszego z tych miejsc,
które je ustawia: własne zmienne żądania, zmienne jego folderów (najpierw najbliższego), wybrane środowisko, a potem
własne zmienne kolekcji. `{{process.env.NAME}}` czyta plik `.env` obok `bruno.json`, a potem własne środowisko
Navigatora.

*Środowiska...* wymienia środowiska kolekcji (`environments/NAME.bru`) i zmienne każdego z nich. Zmienna oznaczona
jako *Sekret* trzyma swoją wartość w pęku kluczy pulpitu, nigdy w pliku: plik tylko ją nazywa, więc kolekcję można
udostępnić bez jej haseł i tokenów. Bez pęku kluczy wpisz wartość sekretu do pliku `.env` pod tą samą nazwą.

## Historia

Każde wysłane żądanie jest przechowywane razem z tym, co wróciło. *Historia...* je wymienia; filtr zostawia wiersze
zawierające to, co w nim wpisano. `Enter` otwiera żądanie takie, jakie zostało wysłane, niezapisane, z pokazaną
odpowiedzią; `F3` pokazuje odpowiedź; `Del` usuwa wpis. *Wyczyść historię* na stronie *Start* w *Opcje > Ustawienia*
opróżnia ją przy każdym uruchomieniu, tak jak własne historie Navigatora.

## W panelach

Kolumna *Metoda*, zaznaczona w *Ustawienia kolumn*, pokazuje metodę każdego żądania obok jego nazwy. Kliknięcie
prawym przyciskiem na pliku `.bru` oferuje *Otwórz w kliencie API* i *Kopiuj jako cURL* -- żądanie takie, jak jest
zapisane.

## Ustawienia

*Opcje > Ustawienia > Klient API* zawiera limit czasu, czy podążać za przekierowaniami i czy sprawdzać certyfikaty,
największą czytaną treść odpowiedzi, ile żądań przechowuje historia i czy `Enter` na pliku `.bru` otwiera go tutaj.
Wtyczka potrzebuje `httpx`; bez niego nic nie jest wysyłane, a okno żądania mówi, co zainstalować.
