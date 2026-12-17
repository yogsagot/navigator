# Pliki binarne

Wtyczka binaries pokazuje, czym jest plik wykonywalny lub biblioteka. `F3` na takim pliku otwiera go jako drzewo, tak
jak `F3` pokazuje dane pliku JSON: gałąź otwiera się klawiszem `Enter` lub `Right`, szuka się klawiszem `F7`, wartość
kopiuje się przez `Ctrl+Shift+C`. `Shift+F3` przechodzi do bajtów pliku, a `Alt+F3` od razu pokazuje bajty.

Plik jest rozpoznawany po pierwszych bajtach, nie po nazwie, więc otwiera się też program bez rozszerzenia:

| Rodzaj | Skąd pochodzi |
|---|---|
| ELF | Linux, systemy BSD i większość innych systemów Unix: programy, biblioteki `.so`, obiekty `.o`, moduły jądra |
| PE | Windows i EFI: `.exe`, `.dll`, `.sys`, `.efi` |
| Mach-O | macOS i iOS, w tym pliki uniwersalne zawierające kilka architektur |

## Co zawiera drzewo

- **Plik**: ścieżka, rozmiar i rodzaj.
- **Nagłówek**: 32 lub 64 bity, kolejność bajtów, procesor, typ (program, biblioteka, obiekt), punkt wejścia. Dla ELF
  także interpreter programu (dynamiczny konsolidator).
- **Nagłówki programu**, **Sekcje** (ELF, PE), **Polecenia ładowania** i **Segmenty** (Mach-O): gdzie każda część
  leży w pliku i w pamięci.
- **Dynamiczne** (ELF): biblioteki, których potrzebuje, jego własny soname i ścieżki wyszukiwania (run paths).
- **Wymagane biblioteki**: każda biblioteka, którą wczytuje, i gdzie zostałaby znaleziona na tym komputerze, albo
  *nie znaleziono*. Dla ELF to jest to, co zrobiłby dynamiczny konsolidator: ścieżki wyszukiwania, `LD_LIBRARY_PATH`,
  `/etc/ld.so.cache` i katalogi domyślne, przy czym brana jest tylko biblioteka dla tego samego procesora i rozmiaru.
  **Wszystkie wczytane biblioteki** śledzi też potrzeby samych bibliotek, tak jak `ldd`, niczego nie uruchamiając.
  Dla pliku Windows szuka się tylko w jego własnym katalogu.
- **Symbole**, **Symbole dynamiczne** (ELF, Mach-O), **Importy** i **Eksporty** (PE): każda nazwa, jej rodzaj i
  adres albo *niezdefiniowany*, gdy dostarcza ją inna biblioteka.
- **Ciągi**: ciągi czytelnego tekstu w pliku, tak jak znajduje je `strings`, każdy pod swoim przesunięciem.
- **Problemy**: czego nie dało się odczytać, gdy plik jest uszkodzony lub ucięty. To, co dało się odczytać, i tak
  jest pokazywane.

Duży plik jest czytany pod okienkiem *Odczyt pliku*, które `Esc` anuluje. Tak czytane są tylko pliki na dysku; na
innym napędzie `F3` pokazuje bajty.

Menu kontekstowe panelu (w sekcji *Wtyczki*) ma na pliku wykonywalnym lub bibliotece pozycję *Informacje o pliku binarnym*,
która otwiera drzewo nawet wtedy, gdy `F3` jest ustawione na pokazywanie bajtów.

## Ustawienia

`Opcje > Ustawienia > Pliki binarne`:

| Ustawienie | Co robi |
|---|---|
| *F3 otwiera informacje o pliku wykonywalnym* | Wyłączone: `F3` pokazuje bajty pliku binarnego tak jak każdego pliku; menu kontekstowe (w sekcji *Wtyczki*) nadal otwiera drzewo |
| *Najkrótszy ciąg* | Najmniejsza liczba znaków z rzędu liczona jako ciąg (początkowo 6) |
| *Maks. liczba ciągów* | Największa liczba ciągów w drzewie (początkowo 50000); 0 nie pokazuje żadnego i czyta szybciej |
