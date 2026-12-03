# La calcolatrice

`Ctrl+F6`, oppure *Utilità > Calcolatrice*, apre la calcolatrice. Scrivi un'espressione sulla riga, e il suo valore
viene calcolato mentre scrivi. `Enter` la valuta: l'espressione entra nella cronologia della riga e il valore resta
selezionato, così una cifra inizia un nuovo calcolo e un operatore prosegue dal valore.

![La faccia Semplice della calcolatrice, con un'espressione sulla riga e il valore sotto](shots/calculator.svg)

## Le quattro facce

La calcolatrice ha quattro facce, che si scelgono dalla striscia in alto, dal menu *Calcolatrice*, oppure premendo
di nuovo `Ctrl+F6` per passare alla successiva. Ricorda l'ultima faccia che hai usato.

- *Semplice* è una calcolatrice tascabile: cifre e le quattro operazioni.
- *Classica* mostra il valore in cinque forme insieme: decimale, esadecimale, binaria, ottale e notazione
  scientifica.
- *Scientifica* aggiunge funzioni, la scelta dell'unità degli angoli, una memoria e l'ultimo risultato.
- *Programmatore* lavora con numeri interi di una dimensione scelta, in quattro basi.

In *Semplice*, *Scientifica* e *Programmatore* un tastierino sotto la riga scrive in essa, come fa la tastiera. Un
tasto funzione avvolge il numero prima del cursore: `9` e poi `√` dà `SQRT(9)`.

## Espressioni

| Scrivi | Che cos'è |
|---|---|
| `12`, `1.5`, `.5`, `1E+3` | Numeri |
| `$FF`, `0FFh`, `0x1F` | Numeri esadecimali |
| `101b`, `0b101` | Numeri binari |
| `17o` | Un numero ottale |
| `+`, `-`, `*`, `/` | Le quattro operazioni |
| `^` | Una potenza: `2^10` |
| `%` | Il resto della divisione di due numeri interi |
| `&`, `\|`, `\`, `~` | And, or, or esclusivo e not bit a bit |
| `<<`, `>>` | Scorrimenti |
| `=`, `<>`, `<`, `>`, `<=`, `>=` | Confronti, che danno 1 o 0 |
| `&&`, `\|\|` | And e or di due valori di verità |
| `(`, `)` | Parentesi |
| `PI` | Il numero π |

Maiuscole e minuscole sono equivalenti. Moltiplicazione e divisione vengono prima di addizione e sottrazione, e la
potenza prima di tutte.

Le funzioni sono `SIN`, `COS`, `TAN`, `CTAN`, `ARCTAN`, `SQR` (il quadrato), `SQRT` (la radice quadrata), `LN`, `LG`
(il logaritmo in base dieci), `EXP`, `SIGN`, e `IF(condition, a, b)`, che vale `a` quando la condizione è vera e
`b` altrimenti.

## Classica

![La faccia Classica: l'espressione 2*(3+4) e il suo valore 14 in forma decimale, esadecimale, binaria, ottale ed esponenziale, con Copia come che sceglie quale viene copiata](shots/calculator-classic.svg)

Le cinque righe mostrano il valore in ciascuna forma; un numero non intero mostra la sua parte intera in
esadecimale, binario e ottale.

- *Calcola* calcola l'espressione, come fa `Enter`.
- *Copia come* sceglie la forma, e *Copia* mette il valore negli appunti in quella forma.
- *Chiudi* chiude la calcolatrice.

## Scientifica

![La faccia Scientifica: sqrt(2)*sin(45) calcolato in gradi come 1, con Deg, Rad e Grad e il tastierino delle funzioni](shots/calculator-scientific.svg)

- *Deg*, *Rad* e *Grad* scelgono l'unità che le funzioni trigonometriche ricevono e restituiscono.
- Altre funzioni: `ASIN`, `ACOS`, `ATAN`, `SINH`, `COSH`, `TANH`, `ABS`, `CBRT`, `ROOT(x, n)`, `LOG`, `LOG2`,
  `FACT`, e `!` dopo un numero per il suo fattoriale. `E` è il numero e.
- `ANS`, o il tasto *Ans*, è l'ultimo valore calcolato.
- I tasti della memoria: *MS* memorizza il valore, *MR* lo richiama, *M+* e *M−* vi aggiungono e vi sottraggono, e
  *MC* la azzera.
- *2nd* e *hyp* cambiano ciò che scrivono i tasti funzione: le funzioni inverse e quelle iperboliche.

## Programmatore

![La faccia Programmatore: 255*3+1 mostrato come 2FE, 766, 1 376 e 10 1111 1110 nelle quattro basi, la dimensione della parola, Con segno, e il tastierino delle cifre esadecimali e delle operazioni sui bit](shots/calculator-programming.svg)

- *HEX*, *DEC*, *OCT* e *BIN* scelgono la base in cui scrivi i numeri. Il valore è mostrato in tutte e quattro.
- *QWORD*, *DWORD*, *WORD* e *BYTE* scelgono la dimensione del numero: 64, 32, 16 o 8 bit. Un risultato che non ci
  sta viene troncato a quella dimensione.
- *Con segno* legge il numero come dotato di segno. Se non è spuntata, il numero non è mai negativo.
- La divisione dà un numero intero.
- Le operazioni si possono scrivere anche come parole: `AND`, `OR`, `XOR`, `NAND`, `NOR`, `NOT`, `MOD`, `SHL`,
  `SHR`, `SAR`, `ROL` e `ROR`.
- *Tastierino a bit*, nel menu *Calcolatrice*, mostra i 64 bit al posto dei tasti. Un clic o `Space` inverte un
  bit.

## Tasti

| Tasto | Che cosa fa |
|---|---|
| `Enter` | Valuta |
| `Ctrl+F6` | La faccia successiva |
| `Ctrl+1` a `Ctrl+4` | Semplice, Classica, Scientifica, Programmatore, dove il terminale invia questi tasti |
| `Down` sulla riga | La cronologia delle espressioni |
| `Esc` | Chiude la calcolatrice |
