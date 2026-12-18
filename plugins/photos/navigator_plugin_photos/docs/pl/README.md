# Zdjęcia

Wtyczka photos pokazuje w panelach, co mówi EXIF obrazu, zmienia nazwy obrazów według tego, kiedy zostały wykonane,
i przekształca wiele obrazów naraz. Potrzebuje Pillow, biblioteki obrazów dla Pythona (`pip install Pillow`); bez
niej polecenia są wyszarzone i to mówią.

## W panelach

Okno *Ustawienia kolumn* (`Alt+K`) ma dla widoku szczegółowego trzy kolumny, na początku wyłączone:

| Kolumna | Co pokazuje |
|---|---|
| *Wykonano* | Kiedy obraz został wykonany, tak jak zapisał to aparat |
| *Aparat* | Producent i model aparatu |
| *Piksele* | Jego szerokość i wysokość, tak jak jest widziany (obraz, który aparat zapisał jako obrócony, jest pokazywany obrócony) |

`Alt+B` (kolejność sortowania) ma *wg daty wykonania*: obrazy od najstarszego, a potem pliki, które nie mówią, kiedy
zostały wykonane.

Obrazy są odczytywane tylko wtedy, gdy widać jedną z tych kolumn albo panel jest posortowany według daty wykonania,
więc w katalogu, w którym się z nich nie korzysta, wtyczka nic nie kosztuje. Odczytywane są obrazy JPEG, TIFF, PNG,
WebP oraz (z wtyczkami Pillow dla nich) HEIC i AVIF.

## Zmiana nazw wg daty wykonania

Zaznacz obrazy i wybierz `Narzędzia > Wtyczki > Zdjęcia (EXIF) > Zmień nazwy wg daty wykonania...` albo tę samą
pozycję w menu prawego przycisku myszy na obrazie (pod *Wtyczki*). Otwiera to okno zmiany nazw grupy (`Alt+A`) z datą
wykonania każdego obrazu jako jego czasem i maską nazwy `[Y]-[M]-[D]_[h][m][s]`, więc `IMG_4021.jpg` staje się
`2026-07-14_183302.jpg`. Wszystko, co robi to okno, jest dostępne: zmiana maski (`[Y][M][D]_[C:3]`, `[N]_[Y]`...),
podgląd każdej nowej nazwy, zanim cokolwiek zostanie przemianowane, i cofnięcie zmiany nazw przez `Ctrl+Z`. Obraz,
który nie mówi, kiedy został wykonany, używa czasu swojego pliku.

Maska, od której tu zaczęto, nie jest zachowywana jako własna maska okna: następne `Alt+A` zaczyna od tej, której
ostatnio w nim użyto.

## Przekształcanie obrazów

Zaznacz obrazy i wybierz `Narzędzia > Wtyczki > Zdjęcia (EXIF) > Przekształć obrazy...`:

| Opcja | Co robi |
|---|---|
| *Obróć pionowo* | Obraca każdy obraz tak, jak według zapisu aparatu był trzymany, żeby wszędzie był pokazywany właściwą stroną do góry |
| *Pomniejsz* | Zmniejsza obraz, którego najdłuższy bok ma więcej niż podana liczba pikseli; mniejszy zostaje bez zmian |
| *Usuń metadane* | Pomija EXIF (aparat, ustawienia, miejsce wykonania) i profil kolorów. Zrób to przed udostępnieniem obrazów |
| *Zachowaj czasy plików* | Nowe pliki zachowują czasy modyfikacji oryginałów |
| *Format pliku* | Zapisuje jako JPEG, PNG, WebP lub TIFF albo każdy w jego własnym formacie |
| *Jakość* | Dla JPEG i WebP: 95 trudno odróżnić od oryginału, niższa to mniejszy plik |
| *Zapisz* | Na oryginałach albo jako nowe pliki z przyrostkiem dodanym do nazwy (`photo_edited.jpg`) |

Każde ponowne zapisanie JPEG traci nieco jakości, cokolwiek zostanie wybrane. Konwersja do innego formatu zapisuje
nowy plik (`photo.png`) i pozostawia oryginał. Każdy obraz jest zapisywany w całości albo wcale: ten, który się nie
uda, jest wymieniony na końcu, a pozostałe zostają wykonane.
