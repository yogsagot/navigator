<!-- source: 224a1c60d88c -->
# Przewodniki programisty

Każdy przewodnik to niewiele prozy i dużo kodu. Za pierwszym razem warto czytać je po kolei: każdy opiera się na
poprzednich. Nazwy prowadzą do [dokumentacji biblioteki](../../reference/README.md).

## navkit: rdzeń aplikacji

1. [Przegląd](01-overview.md) -- trzy warstwy, repozytorium, pierwsza aplikacja
2. [Pętla zdarzeń](02-event-loop.md) -- jedna pętla asyncio, partie, efekty, klatki, zadania i wątki
3. [Widżety](03-widgets.md) -- geometria, rysowanie, fokus, wejście, drzewo widżetów i jego cykl życia
4. [Wartości reaktywne](04-reactive.md) -- `reactive`, `computed`, `effect` i wiązania
5. [Zdarzenia, polecenia i klawisze](05-events-commands-keys.md) -- emitowanie zdarzeń, polecenia, tablice klawiszy,
   pasek klawiszy
6. [Arkusze stylów](06-stylesheets.md) -- `.nss`, kaskada, części i właściwości stylu

## navml: znaczniki i biblioteka widżetów

7. [Język `.nml`](07-nml-syntax.md) -- dokument od początku do końca
8. [Komponenty](08-components.md) -- połowa w znacznikach i połowa w Pythonie, `navml build`, domieszki
9. [Okna dialogowe i kontrolki](09-dialogs-and-controls.md) -- jak zbudować okno dialogowe, uruchomić je i odczytać
   odpowiedź
10. [Okna i menu](10-windows-and-menus.md) -- pulpit, okna, pasek menu, menu kontekstowe
11. [Widżety z poziomu Pythona](11-widgets-from-python.md) -- tworzenie, zmiana, wiązanie, usuwanie i zamykanie w
    kodzie
12. [Baza danych](12-database.md) -- modele, zapytania i dokumenty modeli
13. [Tłumaczenie i tekst od prawej do lewej](13-i18n.md) -- `tr`, katalogi, rysowanie tekstu bezpieczne dla bidi

[Galeria widżetów](widgets/README.md) ma stronę dla każdego wspólnego widżetu: obraz, znaczniki, to samo w
Pythonie, jego właściwości i klawisze.

## Navigator: menedżer plików

14. [Navigator od środka](14-navigator-app.md) -- aplikacja, panele, polecenia, ustawienia, operacje na plikach,
    napędy
15. [Pisanie wtyczki](15-plugins.md) -- wtyczka od `plugin.toml` do zarejestrowanego polecenia
16. [Testowanie](16-testing.md) -- uruchamianie aplikacji bez ekranu (headless) i sprawdzanie jej
17. [Rozszerzanie edytora i podglądu](17-editor-extensions.md) -- rozszerzenia edytora i ich oznaczenia, polecenia w
    edytorze, obszary obok tekstu, renderowanie tak jak F3
