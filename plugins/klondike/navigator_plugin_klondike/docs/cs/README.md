# Solitaire Klondike

Pasiánsová hra pro jednoho hráče. Zvolte `≡ > Hry > Solitaire Klondike`.

## Pravidla

Balíček se rozdá do sedmi sloupců, poslední karta každého lícem nahoru; zbytek je talon, vlevo nahoře. Přesuňte všech
52 karet nahoru na čtyři cílové hromádky vpravo nahoře: každá začíná esem a staví se vzestupně v jedné barvě až po
krále.

- Ve sloupcích jde karta na kartu o stupeň vyšší opačné barvy (červená 7 na černou 8). Takto postavená řada se
  přesouvá celá.
- Na prázdný sloupec lze dát jen krále (se vším, co je na něm postaveno).
- Když se karty lícem nahoru ze sloupce odeberou, karta pod nimi se otočí lícem nahoru.
- Talon rozdává na odkládací hromádku vedle sebe, po jedné kartě nebo po třech (viz Volby); hrát lze jen vrchní kartu
  odkládací hromádky. Když je talon prázdný, vezme odkládací hromádku zpět a rozdává znovu.

## Hraní

Myší: klepnutím na kartu ji zvednete i s kartami na ní; klepnutím na hromádku je tam položíte. Klepnutí na talon
líže. Dvojité klepnutí pošle kartu na její cílovou hromádku.

| Klávesa | Co dělá |
|---|---|
| `Left`, `Right` | Přesouvá kurzor z hromádky na hromádku |
| `1`–`7` | Přejde na daný sloupec |
| `Up`, `Down` | Ve sloupci karta, která se zvedne (a s ní ty pod ní) |
| `Enter` | Zvedne, nebo položí na hromádku pod kurzorem |
| `Esc` | Vrátí zvednuté zpět (když není nic zvednuto: zavře okno) |
| `Space` | Lízne z talonu |
| `F`, `Ins` | Pošle kartu pod kurzorem na její cílovou hromádku |
| `Ctrl+Z`, `Alt+Backspace` | Zpět |
| `F3` | Dohrát zbytek: jakmile jsou všechny karty lícem nahoru, vše zbylé půjde nahoru samo |
| `F2` | Nové rozdání |
| `F4` | Výsledky |
| `F5` | Volby |

Zvednuté karty jsou zobrazeny žlutě. Karty lícem dolů ve sloupci jsou složeny do jedné karty s jejich počtem. Tahy a
čas jsou zobrazeny nad stolem; hodiny se spustí vaším prvním tahem a stojí, dokud jste v jiném okně.

## Výsledky

Pro každý způsob líznutí: odehraná a vyhraná rozdání, nejrychlejší výhra a výhra s nejmenším počtem tahů. Rozdání se
počítá jako odehrané, jakmile v něm uděláte tah.

## Volby

Líznutí po jedné kartě, nebo po třech kartách (těžší). OK rozdá znovu. Ukládá se v `navigator.ini` jako `draw` v sekci
`[plugin_klondike]`.
