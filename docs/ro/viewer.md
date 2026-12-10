# Vizualizatorul

`F3` afișează fișierul de sub cursor fără a-l modifica. Se deschide imediat, oricât de mare ar fi fișierul.

![Vizualizatorul pe un fișier Python, cu textul colorat și poziția în fișier pe marginea de jos](shots/viewer.svg)

## Taste

| Tastă | Ce face |
|---|---|
| `Up`, `Down`, `PgUp`, `PgDn` | Derulează |
| `F2` | Încadrează liniile lungi sau oprește încadrarea |
| `F4` | Comută între text, hex și dump |
| `F5` | Salt la o adresă |
| `F6` | Schimbă filtrul de caractere |
| `F7` | Caută; `Shift+F7` caută din nou, `Ctrl+F7` înapoi |
| `Shift+F3` | Afișează un fișier Markdown, HTML sau similar randat, ori ca sursă |
| `Shift+F4` | Editează fișierul |
| `Shift+F5` | Salvează fișierul sub alt nume |
| `Shift+F6` | Alege codificarea în care este citit textul |
| `Ctrl+T` | Urmărește sfârșitul unui fișier care crește |
| `Ctrl+G` | Afișează doar liniile care conțin un text |
| `Alt+PgDn` | Listează fișierele vizualizate anterior |
| `Esc`, `F3` | Închide vizualizatorul |

![Același fișier în modul hex: deplasamentul, octeții și caracterele pe care le reprezintă](shots/viewer-hex.svg)

Aceleași comenzi se află în meniul *Vizualizare*, care apare pe bara de meniu cât timp un vizualizator este deschis.

În modul hex puteți modifica octeți: tastați cifre hexazecimale peste ei sau apăsați `Tab` și tastați caractere.
`Shift+F2` scrie modificările în fișier.

## Deschiderea unui fișier

| Tastă sau element | Ce face |
|---|---|
| `F3`, *Fișier > Vizualizare > Ca atare* | Afișează fișierul de sub cursor în felul cel mai potrivit tipului său, vedeți mai jos |
| `Alt+F3`, *Fișier > Vizualizare > Vizualizare alternativă* | Îl afișează în vizualizatorul Navigator, niciodată ca tabel, ca arhivă sau cu programul din `viewers.ini` |
| *Fișier > Vizualizare > Ca text*, *Ca hex* | Deschide vizualizatorul în modul text sau hex |
| *Fișier > Vizualizare > Ca bază de date* | Deschide un fișier dBase sau SQLite ca [tabel](#tabele), oricare i-ar fi numele |
| *Fișier > Vizualizare > Ca foaie de calcul* | Deschide un fișier CSV sau TSV ca tabel |
| *Fișier > Vizualizare > Deschidere* | Afișează un fișier pe care îl alegeți într-o [casetă de fișiere](dialogs.md#alegerea-unui-fișier), fără a fi nevoie de managerul de fișiere |
| `Alt+PgDn` | Afișează un fișier din lista fișierelor vizualizate anterior |

`F3` deschide un fișier dBase, SQLite sau CSV ca tabel și intră într-o arhivă, la fel ca `Enter`. Altfel, când
`viewers.ini` numește un program pentru fișier, acel program îl afișează ([asocieri de fișiere](user-menu.md#asocieri-de-fișiere));
în caz contrar îl afișează vizualizatorul Navigator. Cu opțiunea *Vizualizator intern* debifată pe pagina
[Sistem](settings.md#sistem) a setărilor, `F3` rulează programul din `viewers.ini`, iar în lipsa lui `$PAGER`.

`F3` pe un director calculează dimensiunea a tot ce conține.

## Ce afișează în mod special

Unele fișiere sunt afișate altfel decât ca text. `Shift+F3`, sau *Vizualizare > Vedere markup*, comută între
această afișare și textul propriu-zis al fișierului; un semn pe marginea de jos, de exemplu `{Markdown}`, este tăiat
cu o linie cât timp vedeți textul, iar un clic pe el comută de asemenea.

![Un fișier Markdown afișat ca pagină: un titlu subliniat, un paragraf, o listă cu buline și un tabel, iar {Markdown} pe marginea de jos](shots/markup-view.svg)

- **Markdown și HTML** sunt afișate ca pagină: titlurile, listele, tabelele, citatele și blocurile
  de cod sunt așezate în pagină, iar paragrafele sunt rearanjate la lățimea ferestrei. Terminalul dumneavoastră poate
  deschide o legătură din pagină. Căutarea cu `F7` caută în textul fișierului însuși și arată locul pe pagină.
- Cu [pluginul](plugins.md) *documents*, **fișierele reStructuredText, EPUB, Word și OpenDocument** sunt afișate tot ca pagină,
  iar **un PDF** ca text, pagină cu pagină: imaginile din el sunt omise, iar `F7` nu găsește textul unui PDF, care
  este împachetat în interiorul fișierului.
- **Arta ANSI** (`.ans`) este desenată în propriile culori, așa cum o desena un ecran DOS sau un BBS: blocurile și
  liniile din pagina de cod 437, cele șaisprezece culori VGA și mișcările cursorului. `Shift+F3` arată în schimb
  codurile ei de control.
- **O imagine** este desenată ca imagine pe un terminal care poate desena una, prin protocolul grafic kitty sau
  sixel. Majoritatea tipurilor de imagini au nevoie de pachetul Python Pillow (`pip install navigator-fm[images]`);
  fără el este desenat doar un PNG pe kitty. În rest sunt afișați octeții imaginii. `--graphics` din
  [linia de comandă](command-line.md#culori-și-caractere) spune ce poate face terminalul atunci când interogarea
  lui dă greș.
- **JSON, YAML, TOML, XML și listele de proprietăți** se deschid ca text, iar `Shift+F3` le afișează ca
  [arbore de date](#arborele-de-date).
- **Fișierele dBase, SQLite și CSV** se deschid ca [tabel](#tabele) de înregistrări, într-o fereastră proprie.

Un fișier mai mare de 4 MB, sau o imagine mai mare de 64 MB, este afișat ca text. Setările
[Tipuri vizualizare](settings.md#tipuri-vizualizare) spun ce tipuri sunt afișate în mod special și după ce măști de fișiere.

## Vizualizare rapidă

`Ctrl+Q` afișează fișierul de sub cursor în locul celuilalt panou și urmează cursorul pe măsură ce se mișcă. `Tab`
mută tastatura în vizualizare, unde funcționează tastele vizualizatorului.

![Vizualizarea rapidă în locul panoului din dreapta: textul fișierului LICENSE aflat sub cursorul panoului din stânga](shots/quick-view.svg)

## Căutare

`F7` caută în fișier. `Shift+F7` caută din nou, iar `Ctrl+F7` caută înapoi.

![Caseta de căutare a vizualizatorului: textul, același text ca octeți hex, opțiunile și direcția](shots/viewer-find.svg)

- *Caută* este textul căutat. *Hex* este aceeași căutare scrisă ca octeți în cifre hexazecimale; tastați în
  linia care se potrivește cu ceea ce căutați.
- *Majuscule/minuscule* deosebește literele mari de cele mici.
- *Cuvinte întregi* sare peste text acolo unde face parte dintr-un cuvânt mai lung.
- *Direcție*: *Înainte* spre sfârșitul fișierului sau *Înapoi* spre începutul lui.

Căutarea într-un fișier mare își afișează progresul, iar *Oprire*, `Esc` sau `Enter` o încheie.

## Salt la o adresă

`F5` în modul hex cere o *Adresă*, o poziție în fișier scrisă în hex, și afișează fișierul de acolo.

## Filtrarea liniilor

`Ctrl+G`, sau *Vizualizare > Filtrare linii*, afișează doar liniile care conțin un text.

![Caseta Filtrare linii: textul error și opțiunile Expresie regulată, Majuscule/minuscule și Inversare](shots/filter-lines.svg)

- *Expresie regulată* tratează textul ca expresie regulată.
- *Majuscule/minuscule* deosebește literele mari de cele mici.
- *Inversare (liniile care nu se potrivesc)* afișează liniile care nu îl conțin.

## Arborele de date

`Shift+F3` pe un fișier JSON, YAML, TOML, XML sau listă de proprietăți îi afișează datele ca arbore, iar `Shift+F3`
din nou revine la text. Rândul de jos este calea nodului de sub cursor.

![Arborele de date al unui fișier JSON: cheile și valorile lui, ramurile panels și servers deschise, iar .panels, calea nodului de sub cursor, jos](shots/data-tree.svg)

| Tastă | Ce face |
|---|---|
| `F7` | Caută în chei și valori; `Shift+F7` caută din nou |
| `Ctrl+S` | Găsește o cheie pe măsură ce o tastați |
| `Ctrl+Ins` | Copiază calea nodului în clipboard |
| `Ctrl+Shift+C` | Copiază valoarea nodului în clipboard |
| `Shift+F4` | Editează fișierul |
| `Esc` | Închide fereastra |

Meniul *Date* are aceleași comenzi, plus *Extindere tot*.

## Căutarea într-un tabel

`F7` în tabel caută un text în înregistrări. `Shift+F7` repetă căutarea.

- *Text de căutat* este textul căutat.
- *Majuscule/minuscule* deosebește literele mari de cele mici.
- *Domeniu*: *În câmpul cursorului* caută doar în coloana în care se află cursorul, *Toate câmpurile* în fiecare
  coloană.
- *Direcție*: *Înainte* de la cursor spre ultima înregistrare, *Înapoi* spre prima, sau *Tot domeniul* de la prima
  înregistrare încolo.

## Tabele

Un fișier dBase, SQLite sau CSV se deschide ca tabel de înregistrări.

![Un fișier CSV ca tabel: un rând de antet cu cinci coloane și opt înregistrări, iar 1/8 pe marginea de jos](shots/table-view.svg)

- `F2` afișează structura tabelului: câmpurile și tipurile lor.
- `F3` pe un câmp memo afișează textul memo-ului într-o casetă, unde funcționează tastele vizualizatorului.
- `F6` pe un fișier SQLite cere o interogare. Se rulează doar o interogare care citește; fișierul nu este modificat
  niciodată.
- `Shift+F6` pe un fișier CSV sau TSV stabilește cum este împărțit în celule: *Separator* (*Virgulă*,
  *Punct și virgulă*, *Tab*, *Bară verticală* sau *Altul* cu caracterul tastat alături), dacă *Primul rând e antet*,
  și *Codificare*.
