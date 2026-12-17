# Dokumenty

Zásuvný modul documents umožňuje F3 čítať knihy, kancelárske dokumenty, zápisníky, reStructuredText a PDF. Otvoria sa v prehliadači v režime *Vykreslené zobrazenie*, rozložené tak ako stránka HTML: nadpisy, odseky, zoznamy, tabuľky nakreslené znakmi rámčekov a odkazy, ktoré môžete nasledovať. `Shift+F3` alebo `Zobraziť > Vykreslené zobrazenie` sa vráti k vlastným bajtom súboru.

| Súbory | Čo sa zobrazí |
|---|---|
| `.epub` | Kniha EPUB: jej názov, potom všetky kapitoly v poradí čítania |
| `.docx`, `.docm`, `.dotx`, `.dotm` | Dokument Word: nadpisy, číslované zoznamy a zoznamy s odrážkami, tabuľky, tučné písmo a kurzíva, odkazy, potom poznámky pod čiarou a vysvetlivky |
| `.odt`, `.ott` | Text OpenDocument: nadpisy, zoznamy, tabuľky, odkazy, potom poznámky |
| `.ods`, `.ots` | Tabuľkový hárok OpenDocument: každý hárok ako nadpis a tabuľka toho, čo zobrazujú jeho bunky, najviac 2000 riadkov a 256 stĺpcov |
| `.odp`, `.otp` | Prezentácia OpenDocument: každá snímka ako nadpis a jej text |
| `.fb2`, `.fb2.zip` | Kniha FictionBook: názov, autori, anotácia, potom jej kapitoly, básne a mottá |
| `.ipynb` | Zápisník Jupyter: jeho bunky Markdown, každá bunka kódu zafarbená podľa jazyka jadra a to, čo bunka vypísala |
| `.rst`, `.rest` | Stránka reStructuredText: oddiely, zoznamy, tabuľky, doslovné bloky a odkazy, číta ju docutils |
| `.pdf` | Text PDF, stranu po strane, číta ho pypdf. Obrázky sa vynechajú a `F7` nenájde text PDF, ktorý je zbalený vo vnútri súboru |

To, čo rozkladá textový procesor – písma, zlomy strán, obrázky, stĺpce –, sa nezobrazí; obrázok je jeho popis v hranatých zátvorkách, ak nejaký má. Otvorí sa súbor do veľkosti 64 MiB; číta sa iba jeho text.

Súbor, ktorý nie je tým, čo hovorí jeho názov, alebo je poškodený, sa otvorí ako stránka, ktorá vysvetľuje prečo. Rovnako aj dokument, ktorý je zašifrovaný, alebo dokument, ktorého časti by sa rozbalili na oveľa viac, než súbor obsahuje.

## Nastavenia

*Možnosti > Nastavenia > Dokumenty* určuje, či F3 vykresľuje reStructuredText a PDF a ktoré názvy súborov každý z nich berie, ako masky oddelené `;`. Vypnutý formát sa otvorí ako vlastný text súboru. Zmeny platia od nasledujúceho súboru, ktorý F3 otvorí.
