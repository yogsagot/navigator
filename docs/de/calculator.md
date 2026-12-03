# Der Rechner

`Ctrl+F6` oder *Extras > Rechner* öffnet den Rechner. Sie tippen einen Ausdruck in die Zeile, und sein Wert wird
schon während des Tippens berechnet. `Enter` wertet ihn aus: Der Ausdruck kommt in den Verlauf der Zeile, und der
Wert bleibt markiert, sodass eine Ziffer eine neue Rechnung beginnt und ein Operator mit dem Wert weiterrechnet.

![Die Ansicht Einfach des Rechners, mit einem Ausdruck in der Zeile und dem Wert darunter](shots/calculator.svg)

## Die vier Ansichten

Der Rechner hat vier Ansichten, die Sie über die Leiste an seinem oberen Rand, über das Menü *Rechner* oder durch
erneutes Drücken von `Ctrl+F6` (die nächste Ansicht) wählen. Er merkt sich die zuletzt verwendete Ansicht.

- *Einfach* ist ein Taschenrechner: Ziffern und die vier Grundrechenarten.
- *Klassisch* zeigt den Wert gleichzeitig in fünf Formen: dezimal, hexadezimal, binär, oktal und in
  wissenschaftlicher Schreibweise.
- *Wissenschaftlich* fügt Funktionen, eine Wahl der Winkeleinheit, einen Speicher und das letzte Ergebnis hinzu.
- *Programmierer* rechnet mit ganzen Zahlen einer gewählten Größe in vier Zahlensystemen.

In *Einfach*, *Wissenschaftlich* und *Programmierer* tippt ein Tastenfeld unter der Zeile in diese hinein, so wie
die Tastatur. Eine Funktionstaste umschließt die Zahl vor dem Cursor: `9` und dann `√` ergibt `SQRT(9)`.

## Ausdrücke

| Sie schreiben | Was es ist |
|---|---|
| `12`, `1.5`, `.5`, `1E+3` | Zahlen |
| `$FF`, `0FFh`, `0x1F` | Hexadezimalzahlen |
| `101b`, `0b101` | Binärzahlen |
| `17o` | Eine Oktalzahl |
| `+`, `-`, `*`, `/` | Die vier Grundrechenarten |
| `^` | Eine Potenz: `2^10` |
| `%` | Der Rest der Division zweier ganzer Zahlen |
| `&`, `\|`, `\`, `~` | Bitweises Und, Oder, exklusives Oder und Nicht |
| `<<`, `>>` | Verschiebungen |
| `=`, `<>`, `<`, `>`, `<=`, `>=` | Vergleiche, die 1 oder 0 ergeben |
| `&&`, `\|\|` | Und, Oder zweier Wahrheitswerte |
| `(`, `)` | Klammern |
| `PI` | Die Zahl π |

Groß- und Kleinbuchstaben sind gleichwertig. Multiplikation und Division gehen vor Addition und Subtraktion, und
eine Potenz geht vor allen.

Die Funktionen sind `SIN`, `COS`, `TAN`, `CTAN`, `ARCTAN`, `SQR` (das Quadrat), `SQRT` (die Quadratwurzel), `LN`,
`LG` (der Logarithmus zur Basis zehn), `EXP`, `SIGN` und `IF(condition, a, b)`, das `a` ist, wenn die Bedingung
wahr ist, und sonst `b`.

## Klassisch

![Die Ansicht Klassisch: der Ausdruck 2*(3+4) und sein Wert 14 dezimal, hexadezimal, binär, oktal und in Exponentialform, wobei Kopie als wählt, welche Form kopiert wird](shots/calculator-classic.svg)

Die fünf Zeilen zeigen den Wert in jeder Form; bei einer nicht ganzen Zahl zeigen hexadezimal, binär und oktal
ihren ganzzahligen Teil.

- *Berechnen* wertet den Ausdruck aus, wie `Enter`.
- *Kopie als* wählt die Form, und *Kopieren* legt den Wert in dieser Form in die Zwischenablage.
- *Schließen* schließt den Rechner.

## Wissenschaftlich

![Die Ansicht Wissenschaftlich: sqrt(2)*sin(45) in Grad berechnet ergibt 1, mit Grad, Rad und Gon und dem Tastenfeld der Funktionen](shots/calculator-scientific.svg)

- *Grad*, *Rad* und *Gon* wählen die Einheit, die die trigonometrischen Funktionen annehmen und liefern.
- Weitere Funktionen: `ASIN`, `ACOS`, `ATAN`, `SINH`, `COSH`, `TANH`, `ABS`, `CBRT`, `ROOT(x, n)`, `LOG`, `LOG2`,
  `FACT` und `!` nach einer Zahl für ihre Fakultät. `E` ist die Zahl e.
- `ANS` oder die Taste *Ans* ist der zuletzt ausgewertete Wert.
- Die Speichertasten: *MS* speichert den Wert, *MR* ruft ihn ab, *M+* und *M−* addieren zu ihm und subtrahieren
  von ihm, und *MC* löscht ihn.
- *2nd* und *hyp* ändern, was die Funktionstasten tippen: die Umkehrfunktionen bzw. die hyperbolischen.

## Programmierer

![Die Ansicht Programmierer: 255*3+1 als 2FE, 766, 1 376 und 10 1111 1110 in den vier Zahlensystemen, die Wortgröße, Vorzeichen und das Tastenfeld mit Hex-Ziffern und Bitoperationen](shots/calculator-programming.svg)

- *HEX*, *DEC*, *OCT* und *BIN* wählen das Zahlensystem, in dem Sie Zahlen eingeben. Der Wert wird in allen vier
  angezeigt.
- *QWORD*, *DWORD*, *WORD* und *BYTE* wählen die Größe der Zahl: 64, 32, 16 oder 8 Bit. Ein Ergebnis, das nicht
  hineinpasst, wird auf diese Größe gekürzt.
- *Vorzeichen* liest die Zahl als vorzeichenbehaftet. Nicht angehakt ist sie nie negativ.
- Die Division ergibt eine ganze Zahl.
- Die Operationen lassen sich auch als Wörter schreiben: `AND`, `OR`, `XOR`, `NAND`, `NOR`, `NOT`, `MOD`, `SHL`,
  `SHR`, `SAR`, `ROL` und `ROR`.
- *Bit-Tastenfeld* im Menü *Rechner* zeigt die 64 Bits anstelle der Tasten. Ein Klick oder `Space` kippt ein Bit.

## Tasten

| Taste | Was sie tut |
|---|---|
| `Enter` | Auswerten |
| `Ctrl+F6` | Die nächste Ansicht |
| `Ctrl+1` bis `Ctrl+4` | Einfach, Klassisch, Wissenschaftlich, Programmierer, sofern das Terminal diese Tasten sendet |
| `Down` in der Zeile | Der Verlauf der Ausdrücke |
| `Esc` | Den Rechner schließen |
