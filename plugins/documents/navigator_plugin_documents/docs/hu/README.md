# Dokumentumok

A documents bővítménnyel az F3 könyveket, irodai dokumentumokat, notebookokat, reStructuredText-et és PDF-et is el tud
olvasni. Ezek a megjelenítő *Jelölőnyelv nézet* módjában nyílnak meg, úgy elrendezve, mint egy HTML-oldal: címsorok,
bekezdések, listák, keretrajzoló karakterekkel rajzolt táblázatok és követhető hivatkozások. A `Shift+F3` vagy a
`Megtekintés > Jelölőnyelv nézet` visszavált a fájl saját bájtjaira.

| Fájlok | Mi jelenik meg |
|---|---|
| `.epub` | Egy EPUB-könyv: a címe, majd minden fejezete olvasási sorrendben |
| `.docx`, `.docm`, `.dotx`, `.dotm` | Egy Word-dokumentum: címsorok, számozott és felsorolásjeles listák, táblázatok, félkövér és dőlt szöveg, hivatkozások, majd a lábjegyzetek és a végjegyzetek |
| `.odt`, `.ott` | Egy OpenDocument-szöveg: címsorok, listák, táblázatok, hivatkozások, majd a jegyzetek |
| `.ods`, `.ots` | Egy OpenDocument-munkafüzet: minden munkalap egy címsor és egy táblázat arról, amit a cellái mutatnak, legfeljebb 2000 sor és 256 oszlop |
| `.odp`, `.otp` | Egy OpenDocument-bemutató: minden dia egy címsor és a szövege |
| `.fb2`, `.fb2.zip` | Egy FictionBook-könyv: cím, szerzők, annotáció, majd a fejezetei, versei és mottói |
| `.ipynb` | Egy Jupyter-notebook: a Markdown-cellái, minden kódcella a kernel nyelve szerint színezve, és amit a cella kiírt |
| `.rst`, `.rest` | Egy reStructuredText-oldal: szakaszok, listák, táblázatok, literális blokkok és hivatkozások, a docutils olvassa be |
| `.pdf` | Egy PDF szövege, oldalanként, a pypdf olvassa be. A képek kimaradnak, és az `F7` nem találja meg a PDF szövegét, amely a fájlba becsomagolva van |

Amit egy szövegszerkesztő elrendez – betűtípusok, oldaltörések, képek, hasábok –, az nem jelenik meg; a kép helyén a
leírása áll szögletes zárójelben, ha van neki. Legfeljebb 64 MiB-os fájl nyílik meg; csak a szövege kerül beolvasásra.

Az a fájl, amely nem az, aminek a neve mondja, vagy sérült, egy oldalként nyílik meg, amely elmondja, miért. Ugyanígy
a titkosított dokumentum, vagy az, amelynek részei kicsomagolva sokkal többet tennének ki, mint amennyit a fájl tartalmaz.

## Beállítások

A *Beállítások > Paraméterek > Dokumentumok* adja meg, hogy az F3 megjeleníti-e a reStructuredText-et és a PDF-et, és
melyik fájlneveket veszi át mindegyik, `;` jellel elválasztott maszkokként. A kikapcsolt formátum a fájl saját
szövegeként nyílik meg. A változások az F3 által megnyitott következő fájltól érvényesek.
