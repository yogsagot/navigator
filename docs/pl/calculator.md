# Kalkulator

`Ctrl+F6` albo *Narzędzia > Kalkulator* otwiera kalkulator. W wierszu wpisuje się wyrażenie, a jego wartość jest
obliczana w trakcie pisania. `Enter` oblicza je: wyrażenie trafia do historii wiersza, a wartość pozostaje
zaznaczona, więc cyfra zaczyna nowe obliczenie, a operator kontynuuje od tej wartości.

![Tryb Prosty kalkulatora z wyrażeniem w wierszu i wartością pod nim](shots/calculator.svg)

## Cztery tryby

Kalkulator ma cztery tryby, wybierane z paska u góry, z menu *Kalkulator* albo ponownym naciśnięciem `Ctrl+F6`,
które przechodzi do następnego. Kalkulator pamięta tryb użyty ostatnio.

- *Prosty* to kalkulator kieszonkowy: cyfry i cztery działania.
- *Klasyczny* pokazuje wartość jednocześnie w pięciu postaciach: dziesiętnej, szesnastkowej, dwójkowej, ósemkowej
  i w notacji naukowej.
- *Naukowy* dodaje funkcje, wybór jednostki kąta, pamięć i ostatni wynik.
- *Programisty* działa na liczbach całkowitych wybranego rozmiaru, w czterech systemach liczbowych.

W trybach *Prosty*, *Naukowy* i *Programisty* klawiatura przycisków pod wierszem wpisuje do niego tak jak
klawiatura komputera. Przycisk funkcji obejmuje liczbę przed kursorem: `9`, a potem `√` daje `SQRT(9)`.

## Wyrażenia

| Co się pisze | Co to jest |
|---|---|
| `12`, `1.5`, `.5`, `1E+3` | Liczby |
| `$FF`, `0FFh`, `0x1F` | Liczby szesnastkowe |
| `101b`, `0b101` | Liczby dwójkowe |
| `17o` | Liczba ósemkowa |
| `+`, `-`, `*`, `/` | Cztery działania |
| `^` | Potęga: `2^10` |
| `%` | Reszta z dzielenia dwóch liczb całkowitych |
| `&`, `\|`, `\`, `~` | Bitowe i, lub, alternatywa wykluczająca oraz negacja |
| `<<`, `>>` | Przesunięcia |
| `=`, `<>`, `<`, `>`, `<=`, `>=` | Porównania, dające 1 albo 0 |
| `&&`, `\|\|` | Logiczne i, lub dwóch warunków |
| `(`, `)` | Nawiasy |
| `PI` | Liczba π |

Wielkie i małe litery są równoważne. Mnożenie i dzielenie mają pierwszeństwo przed dodawaniem i odejmowaniem, a
potęgowanie przed nimi wszystkimi.

Funkcje to `SIN`, `COS`, `TAN`, `CTAN`, `ARCTAN`, `SQR` (kwadrat), `SQRT` (pierwiastek kwadratowy), `LN`, `LG`
(logarytm dziesiętny), `EXP`, `SIGN` oraz `IF(condition, a, b)`, które daje `a`, gdy warunek jest prawdziwy, a
`b` w przeciwnym razie.

## Klasyczny

![Tryb Klasyczny: wyrażenie 2*(3+4) i jego wartość 14 w postaci dziesiętnej, szesnastkowej, dwójkowej, ósemkowej i wykładniczej, z polem Kop. jako wybierającym, która jest kopiowana](shots/calculator-classic.svg)

Pięć wierszy pokazuje wartość w każdej postaci; liczba niecałkowita pokazuje w postaci szesnastkowej, dwójkowej i
ósemkowej tylko swoją część całkowitą.

- *Oblicz* oblicza wyrażenie, tak jak `Enter`.
- *Kop. jako* wybiera postać, a *Kopiuj* umieszcza wartość w schowku w tej postaci.
- *Zamknij* zamyka kalkulator.

## Naukowy

![Tryb Naukowy: sqrt(2)*sin(45) obliczone w stopniach jako 1, z Deg, Rad i Grad oraz klawiaturą funkcji](shots/calculator-scientific.svg)

- *Deg*, *Rad* i *Grad* wybierają jednostkę, którą przyjmują i zwracają funkcje trygonometryczne.
- Więcej funkcji: `ASIN`, `ACOS`, `ATAN`, `SINH`, `COSH`, `TANH`, `ABS`, `CBRT`, `ROOT(x, n)`, `LOG`, `LOG2`,
  `FACT` oraz `!` po liczbie dla jej silni. `E` to liczba e.
- `ANS` albo przycisk *Ans* to ostatnia obliczona wartość.
- Przyciski pamięci: *MS* zapisuje wartość, *MR* ją przywołuje, *M+* i *M−* dodają do niej i odejmują od niej, a
  *MC* ją czyści.
- *2nd* i *hyp* zmieniają to, co wpisują przyciski funkcji: na funkcje odwrotne i na hiperboliczne.

## Programisty

![Tryb Programisty: 255*3+1 pokazane jako 2FE, 766, 1 376 i 10 1111 1110 w czterech systemach, rozmiar słowa, Ze znakiem oraz klawiatura cyfr szesnastkowych i operacji bitowych](shots/calculator-programming.svg)

- *HEX*, *DEC*, *OCT* i *BIN* wybierają system, w którym wpisuje się liczby. Wartość jest pokazywana we
  wszystkich czterech.
- *QWORD*, *DWORD*, *WORD* i *BYTE* wybierają rozmiar liczby: 64, 32, 16 albo 8 bitów. Wynik, który się nie
  mieści, jest obcinany do tego rozmiaru.
- *Ze znakiem* traktuje liczbę jako liczbę ze znakiem. Gdy pole jest odznaczone, liczba nigdy nie jest ujemna.
- Dzielenie daje liczbę całkowitą.
- Działania można też zapisywać słowami: `AND`, `OR`, `XOR`, `NAND`, `NOR`, `NOT`, `MOD`, `SHL`, `SHR`,
  `SAR`, `ROL` i `ROR`.
- *Klawiatura bitowa* w menu *Kalkulator* pokazuje 64 bity zamiast przycisków. Kliknięcie albo `Space`
  przełącza bit.

## Klawisze

| Klawisz | Co robi |
|---|---|
| `Enter` | Oblicza |
| `Ctrl+F6` | Następny tryb |
| `Ctrl+1` do `Ctrl+4` | Prosty, Klasyczny, Naukowy, Programisty, jeśli terminal wysyła te klawisze |
| `Down` w wierszu | Historia wyrażeń |
| `Esc` | Zamyka kalkulator |
