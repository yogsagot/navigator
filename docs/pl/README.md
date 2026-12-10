# Pomoc programu Navigator

Navigator to odtworzenie dwupanelowego menedżera plików DOS Navigator dla współczesnych terminali. Te strony są jego
podręcznikiem: te same pliki pokazuje `F1` wewnątrz programu Navigator.

## Pierwsze kroki

Na górze ekranu jest pasek menu, pod nim dwa [panele](panels.md) z plikami, pod nimi [wiersz poleceń](console.md),
a w ostatnim wierszu pasek klawiszy, który podaje, co robią klawisze funkcyjne. W terminalu, który to zgłasza,
przytrzymanie `Alt`, `Ctrl` lub `Shift` pokazuje, co robią klawisze z tym klawiszem.

| Klawisz | Co robi |
|---|---|
| `Tab` | Przełącza między panelami |
| `Enter` | Wchodzi do katalogu albo otwiera plik |
| `F3`, `F4` | [Wyświetla](viewer.md) lub [edytuje](editor.md) plik |
| `F5`, `F6` | [Kopiuje albo zmienia nazwę i przenosi](file-operations.md#kopiowanie-i-przenoszenie) |
| `F7` | Tworzy katalog |
| `F8` | Usuwa |
| `F10` | Otwiera menu |
| `Ctrl+O` | Pokazuje [konsolę](console.md) za oknami |
| `Alt+X` | Kończy pracę |
| `F1` | Pomoc dotycząca tego, co właśnie robisz; zobacz [O pomocy](help.md) |

Każde polecenie jest w menu, a obok niego jego klawisz. `Alt+Shift+P` znajduje polecenie po wpisaniu części jego
nazwy.

![Menu Plik otwarte pod paskiem menu, przy każdym poleceniu jego klawisz](shots/file-menu.svg)

## Spis treści

Pliki i katalogi:

- [Panele](panels.md): poruszanie się, widoki, sortowanie, zaznaczanie, panel informacyjny, kolumny, filtr,
  wyszukiwanie plików i duplikatów, pliki list
- [Operacje na plikach](file-operations.md): kopiowanie i przenoszenie, zmiana nazwy, usuwanie, cofanie,
  atrybuty, dowiązania, dzielenie i łączenie, UU, sumy kontrolne, konwersja tekstu, otwieranie
  w innej aplikacji, drukowanie
- [Archiwa](archives.md): formaty, otwieranie, testowanie, tworzenie archiwum i wypakowywanie z niego
- [Porównywanie](compare.md): katalogi, okno synchronizacji, dwa pliki
- [Drzewa katalogów](trees.md): drzewo obok panelu, zmiana katalogu, okno drzewa
- [Miejsca inne niż dysk](drives.md): archiwa, serwery, kontenery, woluminy, obrazy dysków, Kosz
- [Praca jako root](as-root.md): robienie tego, do czego brakuje uprawnień, i dostęp roota
- [Połączenia](connections.md): menedżer połączeń, hasła, klucze hostów, przekierowania portów, zapisane
  połączenia
- [Zakładki](bookmarks.md): lista i jej klawisze

Przeglądanie i zmienianie plików:

- [Podgląd](viewer.md): jego klawisze, otwieranie pliku, strony, pliki PDF i obrazy, wyszukiwanie, filtrowanie
  wierszy, drzewo danych, tabele
- [Edytor](editor.md): jego klawisze, otwieranie pliku, bloki, wyszukiwanie i zamiana, przejście do wiersza,
  marginesy, podświetlanie składni
- [Makra](macros.md): nagrane klawisze i makra edytora

Praca z programem Navigator:

- [Wiersz poleceń i konsola](console.md): uruchamianie poleceń, okna poleceń, historie
- [Uruchamianie programu Navigator](command-line.md): opcje polecenia `nav`
- [Okna](windows.md): przechodzenie między oknami, dwa widoki jednego tekstu, operacje w tle, zapisywanie
  pulpitu, lista okien, paleta poleceń
- [Okna dialogowe](dialogs.md): ich klawisze i wybieranie pliku
- [Kopiowanie i wklejanie](clipboard.md): klawisze, narzędzia schowka i to, co robi z nimi każdy terminal
- [Ustawienia](settings.md): każda strona *Opcje > Ustawienia*
- [Klawisze i kolory](customizing.md): skróty klawiszowe, kolory motywu
- [Menu użytkownika i skojarzenia plików](user-menu.md)
- [Wtyczki](plugins.md): włączanie, wyłączanie, instalowanie i usuwanie, katalog, `nav plugin`

Narzędzia:

- [Kalkulator](calculator.md): jego cztery oblicza, wyrażenia i klawisze
- [Narzędzia](utilities.md): środowisko, informacje o systemie,
  kalendarz, tablica znaków, SmartPad, menu systemowe
- [Gra](game.md): jej klawisze, Najlepsza dziesiątka, jej ustawienia

- [O pomocy](help.md): pomoc tam, gdzie jesteś, i klawisze tego okna
