# Praca jako root

Gdy krok wykonywany na dysku zostanie odrzucony z powodu braku uprawnień, Navigator może wykonać go ponownie jako
root. Pyta o hasło przez `sudo` albo pozwala zapytać `pkexec`. Hasło nie jest przechowywane, ale dostęp root
pozostaje otwarty przez kilka minut po ostatnim kroku i zamyka się, gdy Navigator kończy pracę.

## Pytanie Jako root

Gdy kopiowanie, przenoszenie, usuwanie, zmiana nazwy, tworzenie katalogu lub dowiązania, zmiana atrybutów, zapis
w edytorze albo odczyt pliku zostaną odrzucone, komunikat proponuje *Jako root*: obok *Pomiń* i *Anuluj*, gdy są
jeszcze inne pliki, przy których można kontynuować, jak przy kopiowaniu lub usuwaniu, a w pozostałych przypadkach
obok samego *Anuluj*. Po wybraniu tej opcji i podaniu hasła krok zostaje wykonany ponownie jako root -- podobnie
jak każdy kolejny krok tej samej operacji, bez ponownego pytania.

Wejście do katalogu, którego nie wolno czytać, zadaje to samo pytanie. Po odpowiedzi panel wyświetla katalog jako
root: jego ścieżka jest pokazywana jako `root:///path`, a kopiowanie, usuwanie, podgląd, edycja i reszta działają
tam jak wszędzie indziej. Polecenia, które działałyby jako użytkownik, a nie jako root, takie jak *Panel z
polecenia* i *Pokaż twarde dowiązania*, są tam wyszarzone. Przejście w górę do katalogu, który wolno czytać,
przywraca panel na dysk.

## Dostęp root

*Narzędzia > Dostęp root* pyta raz o hasło i utrzymuje dostęp root otwarty: dopóki nie zostanie zamknięty,
katalog, którego nie wolno czytać, otwiera się jako root bez pytania, a [konsola](console.md) uruchamia powłokę
roota, która podąża za panelem. Dopóki dostęp jest otwarty, na pasku menu obok zegara wyświetlany jest napis
*ROOT*, a na pasku klawiszy, gdy pasek menu jest ukryty lub widoczna jest konsola.

*Narzędzia > Zamknij dostęp root* -- ta sama pozycja, przemianowana, gdy dostęp root jest otwarty -- albo
kliknięcie napisu *ROOT* zamyka go: panele przeglądające jako root wracają na dysk, a konsola wraca do Twojej
własnej powłoki.

Dostęp root zamyka się także sam, gdy przez jakiś czas nie był używany, i zawsze, gdy Navigator kończy pracę.

## Ustawienia

Na stronie [System](settings.md#system) ustawień:

- *Dostęp root* wybiera sposób uzyskania uprawnień roota: *Auto* używa `sudo`, a w przeciwnym razie `pkexec`;
  *sudo* i *pkexec* używają danego programu; *Nigdy nie proponuj* wyłącza tę funkcję. Przy *Nigdy nie proponuj*
  albo gdy żaden z programów nie jest zainstalowany, nic nie proponuje *Jako root*.
- *Trzymaj root przez* to liczba minut, przez które dostęp root pozostaje otwarty po ostatnim kroku. Przy `0`
  zamyka się, gdy tylko zakończy się każda operacja.

Gdy Navigator jest już uruchomiony jako root, nic nie jest proponowane: każdy krok jest wykonywany przez roota.
