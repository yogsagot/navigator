# Klawisze i kolory

## Skróty klawiszowe

*Opcje > Konfiguracja > Skróty klawiszowe* zmienia to, który klawisz co robi. Klawisze są wymienione w sekcjach,
po jednej dla każdego miejsca, w którym działają: wszędzie, menedżer plików, edytor, podgląd, okna dialogowe i tak
dalej.

![Okno Skróty klawiszowe: po lewej sekcje, polecenia jednej z nich z ich klawiszami, a po prawej przyciski](shots/key-bindings.svg)

Wybierz polecenie i naciśnij klawisz, który ma je uruchamiać.

*Zapisz* zapisuje cały zestaw do pliku, a *Wczytaj* go wczytuje. Navigator ma cztery zestawy: własny domyślny oraz
zestawy wzorowane na WordStar, DOS Navigator 1.51 i Emacs.

Skróty są przechowywane w `keybindings.ini` w katalogu konfiguracji. Klawisze poruszające kursorem na listach i
w tekście są stałe.

## Kolory

*Opcje > Kolory* zmienia kolory używanego motywu.

![Okno Kolory: wybrana grupa Panel plików, jej elementy, kolory pierwszego planu i tła, atrybuty i próbka tekstu](shots/colors.svg)

- *Grupa* i *Element* wybierają, co kolorować.
- *Pierw. plan* i *Tło* wybierają spośród szesnastu kolorów; pola obok nich przyjmują dowolny kolor, jako nazwę
  lub jako `#rrggbb`.
- Pięć pól ustawia pogrubienie, przyciemnienie, kursywę, podkreślenie i odwrócenie. Pole pokazujące `?` zostawia
  atrybut takim, jaki element dziedziczy.

Ekran zmienia się na bieżąco wraz ze zmianami. *OK* zachowuje zmiany dla tego motywu; *Anuluj* przywraca wszystko.

*Zapisz paletę* zapisuje kolory jako własny motyw, który potem znajdują `--theme` i *Wczytaj paletę*. *Wczytaj
paletę* przejmuje kolory innego motywu.

Aby użyć innego motywu, uruchom Navigator z `--theme NAME`; `--list-themes` podaje ich nazwy.
