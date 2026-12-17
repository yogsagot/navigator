# Dokumenty

Zásuvný modul documents umožní klávese F3 číst knihy, kancelářské dokumenty, notebooky, reStructuredText a PDF. Otevřou
se v prohlížeči v režimu *Vykreslený pohled*, rozvržené tak, jak je rozvržena stránka HTML: nadpisy, odstavce, seznamy,
tabulky nakreslené rámečkovými znaky a odkazy, které můžete následovat. `Shift+F3` nebo `Zobrazit > Vykreslený pohled`
se vrátí k vlastním bajtům souboru.

| Soubory | Co se zobrazí |
|---|---|
| `.epub` | Kniha EPUB: její název, pak všechny kapitoly v pořadí čtení |
| `.docx`, `.docm`, `.dotx`, `.dotm` | Dokument Word: nadpisy, číslované seznamy a seznamy s odrážkami, tabulky, tučné písmo a kurzíva, odkazy, pak poznámky pod čarou a vysvětlivky |
| `.odt`, `.ott` | Text OpenDocument: nadpisy, seznamy, tabulky, odkazy, pak poznámky |
| `.ods`, `.ots` | Tabulka OpenDocument: každý list jako nadpis a tabulka toho, co ukazují jeho buňky, nejvýše 2000 řádků a 256 sloupců |
| `.odp`, `.otp` | Prezentace OpenDocument: každý snímek jako nadpis a jeho text |
| `.fb2`, `.fb2.zip` | Kniha FictionBook: název, autoři, anotace, pak její kapitoly, básně a epigrafy |
| `.ipynb` | Notebook Jupyter: jeho buňky Markdown, každá buňka s kódem obarvená podle jazyka jádra, a to, co buňka vypsala |
| `.rst`, `.rest` | Stránka reStructuredText: oddíly, seznamy, tabulky, doslovné bloky a odkazy, čtené pomocí docutils |
| `.pdf` | Text PDF, stránku po stránce, čtený pomocí pypdf. Obrázky se vynechají a `F7` text PDF nenajde, protože je uvnitř souboru zabalený |

Co rozvrhuje textový editor – písma, zalomení stránek, obrázky, sloupce – se nezobrazí; obrázek je nahrazen svým
popisem v hranatých závorkách, pokud nějaký má. Otevře se soubor do velikosti 64 MiB; čte se jen jeho text.

Soubor, který není tím, co říká jeho název, nebo je poškozený, se otevře jako stránka, která říká proč. Stejně tak
dokument, který je zašifrovaný, nebo takový, jehož části by se rozbalily na mnohem víc, než soubor obsahuje.

## Nastavení

*Volby > Nastavení > Dokumenty* určuje, zda F3 vykresluje reStructuredText a PDF a které názvy souborů každý formát
přebírá, jako masky oddělené `;`. Vypnutý formát se otevře jako vlastní text souboru. Změny platí od dalšího souboru,
který F3 otevře.
