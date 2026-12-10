# El visualitzador

`F3` mostra el fitxer que hi ha sota el cursor sense modificar-lo. S'obre a l'instant, per gran que sigui el fitxer.

![El visualitzador amb un fitxer Python, el text acolorit i la posició dins del fitxer a la vora inferior](shots/viewer.svg)

## Tecles

| Tecla | Què fa |
|---|---|
| `Up`, `Down`, `PgUp`, `PgDn` | Desplaça el text |
| `F2` | Plega les línies llargues o deixa de plegar-les |
| `F4` | Canvia entre text, hexadecimal i volcat |
| `F5` | Va a una adreça |
| `F6` | Canvia el filtre de caràcters |
| `F7` | Cerca; `Shift+F7` torna a cercar, `Ctrl+F7` cerca cap enrere |
| `Shift+F3` | Mostra un fitxer Markdown, HTML o similar renderitzat, o com a codi font |
| `Shift+F4` | Edita el fitxer |
| `Shift+F5` | Desa el fitxer amb un altre nom |
| `Shift+F6` | Tria la codificació amb què es llegeix el text |
| `Ctrl+T` | Segueix el final d'un fitxer que va creixent |
| `Ctrl+G` | Mostra només les línies que coincideixen amb un text |
| `Alt+PgDn` | Llista els fitxers visualitzats abans |
| `Esc`, `F3` | Tanca el visualitzador |

![El mateix fitxer en mode hexadecimal: el desplaçament, els bytes i els caràcters que representen](shots/viewer-hex.svg)

Les mateixes ordres són al menú *Visualitza*, que és a la barra de menús mentre hi ha un visualitzador obert.

En mode hexadecimal es poden canviar bytes: escriviu dígits hexadecimals al damunt, o premeu `Tab` i escriviu
caràcters. `Shift+F2` desa els canvis al fitxer.

## Obrir un fitxer

| Tecla o entrada | Què fa |
|---|---|
| `F3`, *Fitxer > Visualitza > Tal qual* | Visualitza el fitxer que hi ha sota el cursor de la manera que millor es mostra segons el seu tipus, vegeu més avall |
| `Alt+F3`, *Fitxer > Visualitza > Vista alternativa* | El visualitza amb el visualitzador de Navigator, mai com a taula, com a arxiu ni amb el programa de `viewers.ini` |
| *Fitxer > Visualitza > Com a text*, *Com a hex* | Obre el visualitzador en mode text o en mode hexadecimal |
| *Fitxer > Visualitza > Com a base de dades* | Obre un fitxer dBase o SQLite com a [taula](#taules), sigui quin sigui el seu nom |
| *Fitxer > Visualitza > Com a full de càlcul* | Obre un fitxer CSV o TSV com a taula |
| *Fitxer > Visualitza > Obre...* | Visualitza un fitxer que trieu en un [quadre de fitxers](dialogs.md#triar-un-fitxer), sense necessitar el gestor de fitxers |
| `Alt+PgDn` | Visualitza un fitxer de la llista de fitxers visualitzats abans |

`F3` obre com a taula un fitxer dBase, SQLite o CSV i entra dins d'un arxiu, com fa `Enter`. Altrament, si
`viewers.ini` indica un programa per al fitxer, aquest programa el mostra ([associacions de fitxers](user-menu.md#associacions-de-fitxers));
si no, el mostra el visualitzador de Navigator. Si l'opció *Visualitzador intern* és desmarcada a la pàgina
[Sistema](settings.md#sistema) de la configuració, `F3` executa el programa de `viewers.ini` o, si no n'hi ha, `$PAGER`.

`F3` sobre un directori calcula la mida de tot el que conté.

## Què mostra de manera especial

Alguns fitxers es mostren d'una altra manera que no és el seu text. `Shift+F3`, o *Visualitza > Vista de marcatge*,
canvia entre aquesta vista i el text del propi fitxer; una marca a la vora inferior, com ara `{Markdown}`, apareix
ratllada mentre veieu el text, i un clic a la marca també hi canvia.

![Un fitxer Markdown mostrat com a pàgina: un encapçalament subratllat, un paràgraf, una llista amb vinyetes i una taula, i {Markdown} a la vora inferior](shots/markup-view.svg)

- **Markdown i HTML** es mostren com a pàgina: encapçalaments, llistes, taules, cites i blocs de
  codi disposats, i els paràgrafs ajustats a l'amplada de la finestra. El vostre terminal pot obrir un enllaç de la pàgina.
  La cerca amb `F7` cerca al text del propi fitxer i mostra el lloc a la pàgina.
- Amb el [connector](plugins.md) *documents*, **els fitxers reStructuredText, EPUB, Word i OpenDocument** també es mostren com
  a pàgina, i **un PDF** com el seu text, pàgina per pàgina: les imatges que conté s'ometen, i `F7` no troba el
  text d'un PDF, que és empaquetat dins del fitxer.
- **L'art ANSI** (`.ans`) es pinta amb els seus propis colors, tal com el dibuixava una pantalla de DOS o una BBS:
  els blocs i les línies de la pàgina de codis 437, els setze colors VGA i els moviments del cursor. `Shift+F3` en
  mostra en canvi els codis d'escapament.
- **Una imatge** es dibuixa com a imatge en un terminal que en sàpiga dibuixar, mitjançant el protocol gràfic de
  kitty o sixel. La majoria de tipus d'imatge necessiten el paquet de Python Pillow (`pip install navigator-fm[images]`);
  sense ell només es dibuixa un PNG a kitty. En els altres casos es mostren els bytes de la imatge. `--graphics` a la
  [línia d'ordres](command-line.md#colors-i-caràcters) indica què sap fer el terminal quan preguntar-li-ho falla.
- **JSON, YAML, TOML, XML i llistes de propietats** s'obren com a text, i `Shift+F3` els mostra com a [arbre de
  dades](#larbre-de-dades).
- **Els fitxers dBase, SQLite i CSV** s'obren com a [taula](#taules) de registres en una finestra pròpia.

Un fitxer de més de 4 MB, o una imatge de més de 64 MB, es mostra com a text. Els paràmetres de
[Tipus de visualitzador](settings.md#tipus-de-visualització) diuen quins tipus es mostren de manera especial, i amb quines màscares de fitxer.

## Vista ràpida

`Ctrl+Q` mostra el fitxer que hi ha sota el cursor al lloc de l'altre plafó, i segueix el cursor mentre es mou. `Tab`
porta el teclat a la vista, on funcionen les tecles del visualitzador.

![La vista ràpida al lloc del plafó dret: el text del fitxer LICENSE que hi ha sota el cursor del plafó esquerre](shots/quick-view.svg)

## Cerca

`F7` cerca dins del fitxer. `Shift+F7` torna a cercar i `Ctrl+F7` cerca cap enrere.

![El quadre de cerca del visualitzador: el text, el mateix text com a bytes hexadecimals, opcions i la direcció](shots/viewer-find.svg)

- *Cerca* és el text que es vol trobar. *Hex* és la mateixa cerca escrita com a bytes en dígits hexadecimals; escriviu
  a la línia que convingui més al que cerqueu.
- *Distingeix majúscules* distingeix les lletres majúscules de les minúscules.
- *Paraules senceres* passa per alt el text quan és part d'una paraula més llarga.
- *Direcció*: *Cap endavant* cap al final del fitxer, o *Cap endarrere* cap al seu començament.

La cerca en un fitxer gran mostra el seu progrés, i *Atura*, `Esc` o `Enter` la fan acabar.

## Anar a una adreça

`F5` en mode hexadecimal demana una *Adreça*, una posició del fitxer escrita en hexadecimal, i mostra el fitxer des d'allà.

## Filtrar línies

`Ctrl+G`, o *Visualitza > Filtra les línies*, mostra només les línies que contenen un text.

![El quadre Filtra les línies: el text error, i les opcions Expressió regular, Distingeix majúscules i Inverteix](shots/filter-lines.svg)

- *Expressió regular* pren el text com a expressió regular.
- *Distingeix majúscules* distingeix les lletres majúscules de les minúscules.
- *Inverteix (les que no coincideixen)* mostra les línies que no el contenen.

## L'arbre de dades

`Shift+F3` sobre un fitxer JSON, YAML, TOML, XML o de llista de propietats mostra les seves dades com a arbre, i
un altre `Shift+F3` torna al text. La fila de baix és el camí del node que hi ha sota el cursor.

![L'arbre de dades d'un fitxer JSON: les seves claus i valors, les branques panels i servers obertes, i .panels, el camí del node que hi ha sota el cursor, a baix](shots/data-tree.svg)

| Tecla | Què fa |
|---|---|
| `F7` | Cerca a les claus i als valors; `Shift+F7` torna a cercar |
| `Ctrl+S` | Troba una clau mentre l'escriviu |
| `Ctrl+Ins` | Copia el camí del node al porta-retalls |
| `Ctrl+Shift+C` | Copia el valor del node al porta-retalls |
| `Shift+F4` | Edita el fitxer |
| `Esc` | Tanca la finestra |

El menú *Dades* té les mateixes ordres, i *Expandeix-ho tot*.

## Cercar en una taula

`F7` a la taula cerca un text als registres. `Shift+F7` repeteix la cerca.

- *Text a cercar* és el text que es vol trobar.
- *Distingeix majúscules* distingeix les lletres majúscules de les minúscules.
- *Abast*: *Al camp del cursor* mira només la columna on és el cursor, *Tots els camps* totes les columnes.
- *Direcció*: *Cap endavant* des del cursor cap al darrer registre, *Cap endarrere* cap al primer, o *Tot l'abast*
  des del primer registre.

## Taules

Un fitxer dBase, SQLite o CSV s'obre com a taula de registres.

![Un fitxer CSV com a taula: una fila de capçalera de cinc columnes i vuit registres, i 1/8 a la vora inferior](shots/table-view.svg)

- `F2` mostra l'estructura de la taula: els seus camps i els seus tipus.
- `F3` sobre un camp memo mostra el text del memo en un quadre, on funcionen les tecles del visualitzador.
- `F6` en un fitxer SQLite demana una consulta. Només s'executa una consulta de lectura; el fitxer mai no es modifica.
- `Shift+F6` en un fitxer CSV o TSV indica com es divideix en cel·les: el *Delimitador* (*Coma*, *Punt i coma*,
  *Tabulació*, *Pipe*, o *Altres* amb el caràcter escrit al costat), si *La primera fila és capçalera*, i la
  *Codificació*.
