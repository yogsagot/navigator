# Udostępnianie w sieci

Wtyczka share wysyła pliki na telefon, tablet lub inny komputer w tej samej sieci, bez kabli, chmury i aplikacji:
Navigator udostępnia pliki na tymczasowej stronie internetowej, a drugie urządzenie otwiera ją, skanując kod QR.

## Udostępnianie

Zaznacz pliki (i katalogi) i wybierz `Narzędzia > Wtyczki > Udostępnianie w sieci...` albo *Udostępnij w sieci...* w menu
prawego przycisku myszy (pod *Wtyczki*). Otworzy się okno, w którym są:

- kod QR: zeskanuj go aparatem telefonu, aby otworzyć stronę;
- adres do wpisania w przeglądarce innego komputera (*Kopiuj adres* umieszcza go w schowku);
- liczba pobrań, w tytule i obok adresu.

Strona wymienia to, co jest udostępniane: każdy plik do pobrania, każdy katalog jako zip z jego zawartością, a gdy
jest ich więcej niż jeden, wszystko razem jako jeden zip. Zamknij okno lub naciśnij *Zatrzymaj*, aby zakończyć
udostępnianie; kończy się ono także przy wyjściu z Navigatora. Podczas udostępniania można dalej pracować w
Navigatorze.

## Co warto wiedzieć o bezpieczeństwie

- Adres zawiera losowy kod. Urządzenie bez niego – lub z błędnym – dostaje *not found* (nie znaleziono) i nic innego
  nie jest mu nigdy udostępniane: tylko to, co zaznaczono, nigdy inne pliki z komputera. Dowiązanie w udostępnionym
  katalogu, które prowadzi poza niego, jest pomijane w jego zipie.
- Udostępnianie działa tylko w sieci lokalnej i trwa tylko, dopóki jego okno jest otwarte.
- Strona używa zwykłego HTTP, nie HTTPS: każdy w tej samej sieci, kto zobaczy adres, mógłby pobrać pliki. Używaj go
  w sieci, której ufasz (w domu, nie w kawiarnianym Wi-Fi).
- Zapora sieciowa na tym komputerze może blokować inne urządzenia: zezwól na port widoczny w adresie albo ustaw
  stały port (poniżej) i zezwól na niego.

## Odbieranie plików

Gdy `allow_upload` jest włączone, strona ma też *Send files here* (Wyślij pliki tutaj): pliki wysłane z telefonu
trafiają do katalogu panelu, pod własnymi nazwami (z numerem, jeśli nazwa jest zajęta), każdy nie większy niż limit.
Początkowo wyłączone.

## Ustawienia

W `navigator.ini`, w sekcji `[plugin_share]`:

| Ustawienie | Działanie |
|---|---|
| `allow_upload` | Strona przyjmuje wysłane do niej pliki (początkowo wyłączone) |
| `max_upload_mib` | Największy plik, jaki można wysłać, w MiB (2048) |
| `address` | Adres, na którym odbywa się udostępnianie; puste: adres tego komputera w sieci lokalnej |
| `port` | Port; 0 (początkowo): dowolny wolny |

Kod QR wymaga pakietu Pythona `segno`; bez niego okno pokazuje tylko adres.
