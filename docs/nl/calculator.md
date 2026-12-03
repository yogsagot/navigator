# De rekenmachine

`Ctrl+F6`, of *Hulpmiddelen > Rekenmachine*, opent de rekenmachine. U typt een expressie op de regel, en de
waarde ervan wordt berekend terwijl u typt. `Enter` berekent de expressie: die gaat naar de geschiedenis van de
regel en de waarde blijft geselecteerd, zodat een cijfer een nieuwe berekening begint en een operator verder
rekent met de waarde.

![Het gezicht Eenvoudig van de rekenmachine, met een expressie op de regel en de waarde eronder](shots/calculator.svg)

## De vier gezichten

De rekenmachine heeft vier gezichten, te kiezen in de strook bovenaan, in het menu *Rekenmachine*, of door
nogmaals op `Ctrl+F6` te drukken om naar het volgende te gaan. Het gezicht dat u het laatst gebruikte, wordt
onthouden.

- *Eenvoudig* is een zakrekenmachine: cijfers en de vier hoofdbewerkingen.
- *Klassiek* toont de waarde tegelijk in vijf vormen: decimaal, hexadecimaal, binair, octaal en in
  wetenschappelijke notatie.
- *Wetenschappelijk* voegt functies toe, een keuze van de hoekeenheid, een geheugen en het laatste antwoord.
- *Programmeren* werkt met gehele getallen van een gekozen grootte, in vier talstelsels.

In *Eenvoudig*, *Wetenschappelijk* en *Programmeren* typt een blok toetsen onder de regel erin, zoals het
toetsenbord dat doet. Een functietoets omsluit het getal vóór de cursor: `9` en dan `√` geeft `SQRT(9)`.

## Expressies

| U schrijft | Wat het is |
|---|---|
| `12`, `1.5`, `.5`, `1E+3` | Getallen |
| `$FF`, `0FFh`, `0x1F` | Hexadecimale getallen |
| `101b`, `0b101` | Binaire getallen |
| `17o` | Een octaal getal |
| `+`, `-`, `*`, `/` | De vier hoofdbewerkingen |
| `^` | Een macht: `2^10` |
| `%` | De rest bij het delen van twee gehele getallen |
| `&`, `\|`, `\`, `~` | Bitsgewijze en, of, exclusieve of, en niet |
| `<<`, `>>` | Verschuivingen |
| `=`, `<>`, `<`, `>`, `<=`, `>=` | Vergelijkingen, die 1 of 0 geven |
| `&&`, `\|\|` | En, of van twee waarheidswaarden |
| `(`, `)` | Haakjes |
| `PI` | Het getal π |

Hoofdletters en kleine letters zijn gelijk. Vermenigvuldigen en delen gaan vóór optellen en aftrekken, en een
macht gaat vóór alles.

De functies zijn `SIN`, `COS`, `TAN`, `CTAN`, `ARCTAN`, `SQR` (het kwadraat), `SQRT` (de vierkantswortel), `LN`,
`LG` (de logaritme met grondtal tien), `EXP`, `SIGN`, en `IF(condition, a, b)`, dat `a` is als de voorwaarde waar
is en anders `b`.

## Klassiek

![Het gezicht Klassiek: de expressie 2*(3+4) en haar waarde 14 in decimale, hexadecimale, binaire, octale en exponentiële vorm, met Kopie als dat kiest welke vorm wordt gekopieerd](shots/calculator-classic.svg)

De vijf regels tonen de waarde in elke vorm; van een getal dat niet geheel is, tonen hexadecimaal, binair en
octaal het gehele deel.

- *Berekenen* rekent de expressie uit, zoals `Enter` doet.
- *Kopie als* kiest de vorm, en *Kopiëren* zet de waarde in die vorm op het klembord.
- *Sluiten* sluit de rekenmachine.

## Wetenschappelijk

![Het gezicht Wetenschappelijk: sqrt(2)*sin(45) in graden uitgerekend als 1, met Graden, Rad en Grad en het toetsenblok met functies](shots/calculator-scientific.svg)

- *Graden*, *Rad* en *Grad* kiezen de eenheid die de goniometrische functies aannemen en teruggeven.
- Meer functies: `ASIN`, `ACOS`, `ATAN`, `SINH`, `COSH`, `TANH`, `ABS`, `CBRT`, `ROOT(x, n)`, `LOG`, `LOG2`,
  `FACT`, en `!` na een getal voor de faculteit ervan. `E` is het getal e.
- `ANS`, of de toets *Ans*, is de laatst berekende waarde.
- De geheugentoetsen: *MS* slaat de waarde op, *MR* roept haar terug, *M+* en *M−* tellen erbij op en trekken
  ervan af, en *MC* wist haar.
- *2nd* en *hyp* veranderen wat de functietoetsen typen: de inverse functies, en de hyperbolische.

## Programmeren

![Het gezicht Programmeren: 255*3+1 getoond als 2FE, 766, 1 376 en 10 1111 1110 in de vier talstelsels, de woordgrootte, Met teken, en het toetsenblok met hexcijfers en bitbewerkingen](shots/calculator-programming.svg)

- *HEX*, *DEC*, *OCT* en *BIN* kiezen het talstelsel waarin u getallen typt. De waarde wordt in alle vier getoond.
- *QWORD*, *DWORD*, *WORD* en *BYTE* kiezen de grootte van het getal: 64, 32, 16 of 8 bits. Een resultaat dat
  niet past, wordt tot die grootte afgekapt.
- *Met teken* leest het getal als getal met teken. Uitgevinkt is het nooit negatief.
- Delen geeft een geheel getal.
- De bewerkingen kunnen ook als woorden worden geschreven: `AND`, `OR`, `XOR`, `NAND`, `NOR`, `NOT`, `MOD`,
  `SHL`, `SHR`, `SAR`, `ROL` en `ROR`.
- *Bits omzetten met toetsenblok*, in het menu *Rekenmachine*, toont de 64 bits in plaats van de toetsen. Een
  klik of `Space` zet een bit om.

## Toetsen

| Toets | Wat het doet |
|---|---|
| `Enter` | Berekenen |
| `Ctrl+F6` | Het volgende gezicht |
| `Ctrl+1` tot `Ctrl+4` | Eenvoudig, Klassiek, Wetenschappelijk, Programmeren, waar de terminal deze toetsen verstuurt |
| `Down` op de regel | De geschiedenis van expressies |
| `Esc` | De rekenmachine sluiten |
