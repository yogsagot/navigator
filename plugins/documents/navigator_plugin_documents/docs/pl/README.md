# Dokumenty

Wtyczka documents pozwala, by F3 czytał książki, dokumenty biurowe, notatniki, reStructuredText i PDF. Otwierają się
one w *Renderowany widok* podglądu, ułożone tak jak strona HTML: nagłówki, akapity, listy, tabele rysowane znakami
ramek i odnośniki, za którymi można przejść. `Shift+F3` lub `Podgląd > Renderowany widok` wraca do własnych bajtów
pliku.

| Pliki | Co jest pokazywane |
|---|---|
| `.epub` | Książka EPUB: jej tytuł, potem każdy rozdział w kolejności czytania |
| `.docx`, `.docm`, `.dotx`, `.dotm` | Dokument Worda: nagłówki, listy numerowane i punktowane, tabele, pogrubienie i kursywa, odnośniki, potem przypisy dolne i końcowe |
| `.odt`, `.ott` | Tekst OpenDocument: nagłówki, listy, tabele, odnośniki, potem przypisy |
| `.ods`, `.ots` | Arkusz kalkulacyjny OpenDocument: każdy arkusz to nagłówek i tabela tego, co pokazują jego komórki, najwyżej 2000 wierszy i 256 kolumn |
| `.odp`, `.otp` | Prezentacja OpenDocument: każdy slajd to nagłówek i jego tekst |
| `.fb2`, `.fb2.zip` | Książka FictionBook: tytuł, autorzy, adnotacja, potem jej rozdziały, wiersze i motta |
| `.ipynb` | Notatnik Jupytera: jego komórki Markdown, każda komórka kodu pokolorowana w języku jądra i to, co komórka wypisała |
| `.rst`, `.rest` | Strona reStructuredText: sekcje, listy, tabele, bloki dosłowne i odnośniki, odczytane przez docutils |
| `.pdf` | Tekst pliku PDF, strona po stronie, odczytany przez pypdf. Obrazy są pomijane, a `F7` nie znajduje tekstu PDF, który jest spakowany wewnątrz pliku |

To, co układa edytor tekstu — czcionki, podziały stron, obrazy, kolumny — nie jest pokazywane; obraz to jego opis w
nawiasach, jeśli go ma. Otwiera się plik o rozmiarze do 64 MiB; czytany jest tylko jego tekst.

Plik, który nie jest tym, co mówi jego nazwa, albo jest uszkodzony, otwiera się jako strona mówiąca dlaczego. Tak samo
dokument zaszyfrowany albo taki, którego części rozpakowałyby się do znacznie więcej, niż mieści plik.

## Ustawienia

*Opcje > Ustawienia > Dokumenty* określa, czy F3 renderuje reStructuredText i PDF, oraz jakie nazwy plików obejmuje
każdy z nich, jako maski rozdzielone znakiem `;`. Wyłączony format otwiera się jako własny tekst pliku. Zmiany
obowiązują od następnego pliku, który otworzy F3.
