# Kontenery i Android

Wtyczka Kontenery i Android otwiera w panelu pliki wewnątrz działającego kontenera Docker lub Podman albo na telefonie lub tablecie z Androidem: możesz je przeglądać, wyświetlać i edytować oraz kopiować pliki do środka i na zewnątrz klawiszem `F5`. Otwiera tam także powłokę. Każdy krok uruchamia polecenie: `docker exec`, `podman exec` lub `adb shell`, więc to polecenie musi być zainstalowane. Pozycja, której polecenia brakuje, jest wyszarzona, a jej podpowiedź mówi, co zainstalować.

## Otwieranie kontenera lub urządzenia

`Narzędzia > Połączenie > Kontener Docker...`, *Kontener Podman...* lub *Urządzenie Android (adb)...* (także w sekcji *Połączenie* listy `Alt+F1`/`Alt+F2`) otwiera menedżer połączeń taki jak dla innych protokołów. Pod zapisanymi połączeniami wymienia to, co jest dostępne teraz: działające kontenery z ich obrazami albo podłączone urządzenia z ich modelami. Wybierz jedno i *Połącz*. `Ctrl+R` odczytuje listę ponownie, a *Nowe* zachowuje wybrane jako zapisane połączenie.

| Wiersz | Co to jest |
|---|---|
| *Kontener* | Nazwa lub ID kontenera |
| *Użytkownik* | Jako kto uruchamiać polecenia w kontenerze (`exec -u`). Puste oznacza własnego użytkownika kontenera |
| *Numer seryjny* | Numer seryjny urządzenia, tak jak wymienia go `adb devices`. Urządzenie w sieci ma w nim też port |
| *Katalog* | Gdzie zaczyna panel. Puste oznacza katalog roboczy kontenera albo `/sdcard` na urządzeniu |

Z wiersza poleceń: `nav docker://web/srv`, `nav podman://box/` lub `nav adb://R58M123ABC/sdcard/DCIM`.

Urządzenie musi mieć włączone debugowanie USB i zezwolenie na nie dla tego komputera. Urządzenie, które jeszcze na to nie zezwoliło, jest wymienione jako *unauthorized*; zezwól na urządzeniu i spróbuj ponownie.

## Co działa

Przeglądanie, edycja, kopiowanie do środka i na zewnątrz, tworzenie katalogów, zmiana nazw, usuwanie, atrybuty i dowiązania działają, jak na serwerze. Kontener potrzebuje powłoki (`sh`) i zwykłych narzędzi (`ls`, `stat`, `cat`), żeby jego pliki dało się odczytać; kontenera zbudowanego bez nich nie można otworzyć, o czym Navigator informuje. Kontener, który zatrzyma się, gdy jest pokazywany, zamyka połączenie, a panel wraca na dysk.

## Powłoka tam

`Narzędzia > Zdalna powłoka > Kontener Docker...`, *Kontener Podman...* lub *Urządzenie Android (adb)...* wybiera miejsce w tym samym menedżerze połączeń i otwiera tam powłokę w oknie: `docker exec -it` z powłoką logowania użytkownika albo `adb shell`, w wybranym katalogu. Okno zamyka się, gdy powłoka się kończy, i zostaje, gdy samo polecenie się nie powiodło, żebyś mógł przeczytać dlaczego.
