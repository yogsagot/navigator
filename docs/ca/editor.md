# L'editor

`F4` obre a l'editor el fitxer que hi ha sota el cursor. Totes les ordres són també al menú *Editor*, que és a la barra de
menús mentre hi ha un editor obert.

![L'editor amb un fitxer Python: el text acolorit, i la línia, la columna, el final de línia i la codificació al marc inferior](shots/editor.svg)

## Tecles

| Tecla | Què fa |
|---|---|
| `F2` | Desa |
| `Shift+F2` | Desa amb un altre nom |
| `Ctrl+F4` | Tanca l'editor; primer pregunta si el text s'ha canviat |
| `Alt+Backspace` | Desfés |
| `Alt+Shift+Backspace` | Refés |
| `Ctrl+Y` | Suprimeix la línia |
| `Ctrl+Backspace` | Suprimeix la paraula de l'esquerra |
| `Ctrl+N` | Insereix una línia |
| `F7`, `Ctrl+F7` | [Cerca i substitució](#cerca-i-substitució) |
| `Alt+G` | [Vés a una línia](#vés-a-una-línia) |
| `Alt+PgUp` | Llista els fitxers editats abans |

## Obrir un fitxer

| Tecla o entrada | Què obre |
|---|---|
| `F4` | El fitxer que hi ha sota el cursor |
| `Alt+F4`, `Ctrl+K`, *Fitxer > Edita > Edició alternativa* | El fitxer que hi ha sota el cursor a l'altre editor: vegeu avall |
| `Shift+F4`, *Fitxer > Edita > Edita un fitxer nou* | Un fitxer que anomeneu en una [caixa de fitxers](dialogs.md#triar-un-fitxer). Un nom que encara no existeix es crea en desar |
| *Fitxer > Edita > Obre...* | Un fitxer que trieu en una caixa de fitxers, sense necessitat del gestor de fitxers. Un nom que encara no existeix es crea en desar |
| `Alt+PgUp` | Un fitxer de la llista de fitxers editats abans |

`F4` fa servir l'editor del Navigator, i *Edició alternativa* un altre programa: el que `editors.ini` indica per al fitxer
([associacions de fitxers](user-menu.md#associacions-de-fitxers)), o si no una llista dels editors instal·lats al terminal,
com `vim` o `nano`, i el que trieu s'executa en una finestra pròpia. Amb *Editor intern* desmarcat a la pàgina
[Sistema](settings.md#sistema) de la configuració, les dues tecles s'intercanvien: `F4` executa el programa de
`editors.ini`, o si no `$EDITOR`, i *Edició alternativa* fa servir l'editor del Navigator. `Ctrl+K` hi és perquè molts
gestors de finestres tanquen el terminal amb `Alt+F4`.

`F4` sobre un directori n'obre els [atributs del fitxer](file-operations.md#atributs-del-fitxer).

Un fitxer que s'ha editat abans s'obre on el vau deixar.

## Blocs i porta-retalls

Mantingueu premut `Shift` mentre moveu el cursor, o arrossegueu amb el ratolí, per marcar un bloc.

| Tecla | Què fa |
|---|---|
| `Ctrl+Ins`, `Ctrl+C` | Copia el bloc |
| `Shift+Del`, `Ctrl+X` | Retalla el bloc |
| `Shift+Ins`, `Ctrl+V` | Enganxa |
| `Ctrl+Del` | Suprimeix el bloc |
| `Alt+Shift+I`, `Alt+Shift+O` | Sagna i desfà el sagnat del bloc |
| `Alt+Shift+U`, `Alt+Shift+L` | Passa el bloc a majúscules, a minúscules |
| `Alt+T` | Ordena les línies del bloc |
| `Alt+H` | Amaga o mostra el bloc |

[Copiar i enganxar](clipboard.md) explica quines tecles de copiar i enganxar funcionen en quin terminal.

El submenú *Opcions* canvia el comportament d'aquesta finestra, com el sagnat automàtic, els números de línia i el
ressaltat de sintaxi. Amb què comença un editor nou ho estableix la pàgina [Editor/Visualitzador](settings.md#editorvisualitzador)
de la configuració.

## Cerca i substitució

`F7` cerca text i `Ctrl+F7` el substitueix. `Shift+F7` repeteix l'última cerca, substitució inclosa.

El quadre s'obre amb una endevinalla del que cerqueu: el text marcat si és en una sola línia, o si no la paraula que hi ha
sota el cursor.

![El quadre Substitueix de l'editor: el text a cercar, el text nou, opcions, direcció, abast i origen](shots/editor-replace.svg)

- *Text a cercar* és el text que es busca. `Down` a la línia obre l'historial de cerques anteriors.
- *Text nou*, en substituir, és el que hi cal posar en lloc seu.

### Opcions

- *Distingeix majúscules* distingeix les lletres majúscules de les minúscules.
- *Només paraules senceres* omet una coincidència que sigui part d'una paraula més llarga.
- *Pregunta en substituir* pregunta abans de cada substitució: *Sí*, *No*, *Totes* per a aquesta i totes les següents, o
  *Cancel·la*.

### On cercar

- *Direcció*: *Cap endavant* cap al final del text, o *Cap arrere* cap al seu començament.
- *Abast*: *Global* cerca en tot el text, *Text seleccionat* només en el bloc marcat.
- *Origen*: *Tot l'abast* comença al començament de l'abast, *Des del cursor* al cursor.

### Substituir

*OK* substitueix la primera coincidència. *Canvia-ho tot* les substitueix totes, i diu quantes se n'han substituït. Cada
substitució es pot desfer per separat.

### La barra de cerca

`Ctrl+F` i `Ctrl+R` obren una barra dins de la finestra de l'editor en lloc d'un quadre. Cerca mentre escriviu, il·lumina
totes les coincidències que hi ha a la pantalla, i pot cercar per expressió regular.

## Vés a una línia

![El quadre Vés a la línia amb 120, l'últim número escrit, a la seva línia](shots/go-to-line.svg)

`Alt+G` demana un número de línia i hi posa el cursor. Les línies es compten des de l'1. El quadre s'obre amb l'últim
número que heu escrit.

## Marges

![El quadre Formata els marges: el marge esquerre 0, el marge dret 72 i el sagnat de paràgraf 4](shots/margins.svg)

*Editor > Paràgraf > Marges* estableix els tres números entre els quals funciona el format de paràgrafs. Només
s'apliquen a aquesta finestra d'editor; els valors inicials vénen de la configuració de l'editor.

- *Marge esquerre* és la columna on comença cada línia.
- *Marge dret* és l'última columna a què pot arribar una línia.
- *Paràgraf* és la columna on comença la primera línia d'un paràgraf.

Per formatar un paràgraf, marqueu-lo com a bloc i premeu `Alt+J` per justificar-lo, `Alt+L` per alinear-lo al marge
esquerre, `Alt+R` al dret, o `Alt+C` per centrar-lo. Tot el bloc es tracta com un sol paràgraf.

## Ressaltat de sintaxi

L'editor i el visualitzador acoloreixen el text d'un programa, una pàgina web, un fitxer de configuració i molts altres
segons què és cada part. El nom del fitxer, a `highlight.ini`, decideix quin colorejat rep, i en un script sense
extensió coneguda la primera línia, com `#!/bin/sh`: *Opcions > Edita el fitxer de ressaltat* obre aquest fitxer a
l'editor.

```ini
[*.conf]
lexer = ini

[*.txt]
lexer = none
autowrap = on
right_margin = 72
```

- Cada secció és una [màscara de fitxers](panels.md#màscares-de-fitxers). La primera secció que coincideix amb el fitxer i indica
  un `lexer` tria el llenguatge; un fitxer que cap secció accepta es deixa que Pygments l'endevini.
- `lexer` indica el llenguatge, tal com el nomena Pygments (`python3 -m pygments -L lexers` els llista). `none` no
  acoloreix res; `auto` deixa que Pygments l'endevini pel nom i pel contingut.
- Una secció també pot establir les opcions de l'editor per a aquests fitxers, amb els noms que tenen a la secció
  `[editor]` de `navigator.ini`: `auto_indent`, `insert_tabs`, `line_numbers`, `soft_wrap`, `autowrap`, `right_margin`,
  `line_ending` i altres. Cadascuna ve de la primera secció coincident que l'estableix. Els comentaris del mateix fitxer
  les llisten totes. Un fitxer editat abans conserva les opcions amb què es va deixar.

Per a una sola finestra, *Editor > Tipus de fitxer* (`Ctrl+Shift+H`) tria un altre llenguatge, i *Editor > Opcions >
Ressaltat de sintaxi* desactiva i activa el colorejat. Els colors són els del tema.

## Visualització dividida

*Editor > Opcions > Visualització dividida* (`Ctrl+Shift+P`, o `‖` al marc inferior) mostra un fitxer Markdown o HTML
renderitzat a la dreta del seu text, tal com el mostra la [vista de marcatge](viewer.md#què-mostra-de-manera-especial) de `F3`,
i el manté al dia amb el que escriviu. El costat renderitzat segueix el text: el seu cap és la part on és la primera línia
del text que hi ha a la pantalla. Arrossegueu la línia entre els dos per fer qualsevol dels costats més ample; un doble
clic els torna a dividir per igual. L'entrada és en gris per als altres fitxers. Un fitxer s'obre de nou amb la divisió
tal com la vau deixar.

![L'editor amb un fitxer Markdown: el text a l'esquerra, les mateixes notes renderitzades a la dreta](shots/editor-preview.svg)

## Servidors de llenguatge

Un servidor de llenguatge és un programa que entén un llenguatge -- Python, C, Rust, Go, TypeScript i altres -- i diu què
no va bé en un text mentre s'escriu. Amb *Editor > Opcions > Servidor de llenguatge* activat, l'editor obre el text al
servidor per al seu tipus de fitxer, li envia el que escriviu, i subratlla el que el servidor informa. Amb *Números de
línia* activat, una marca al costat del número mostra la línia: un error, un avís o una nota.

El servidor també coneix els noms del text: on es defineix cadascun, on s'usa, i què és.

| Tecla | Què fa |
|---|---|
| `Alt+Down` | Va al problema següent, i en acabar torna al primer; el seu missatge es mostra de passada |
| `Alt+Up` | Va a l'anterior |
| `F12` | Va on es defineix el nom que hi ha sota el cursor, obrint-ne el fitxer si és un altre -- en un projecte, en una pestanya de la finestra del projecte; si hi ha diversos llocs s'ofereixen en un quadre |
| `Shift+F12` | Tots els llocs on s'usa el nom que hi ha sota el cursor, en un quadre; trieu-ne un per anar-hi |
| `Ctrl+Alt+Left` | Torna al lloc des d'on es va fer l'últim `F12` o referència; de nou per al d'abans |
| `Ctrl+Shift+I` | Què diu el servidor del nom que hi ha sota el cursor -- el seu tipus, la seva documentació -- al costat, fins a la tecla següent |
| `Ctrl+Space` | Els noms que poden anar al cursor, en un quadre a sota; escriure en redueix la llista, `Enter` posa el triat en lloc del nom començat. Si n'hi ha un de sol, hi va de seguida |
| `Ctrl+Shift+Space` | La crida on és el cursor: els seus paràmetres, destacant el que s'està escrivint |
| `Ctrl+Alt+L` | Disposa el text com ho fa el servidor: sagnats, espais, salts de línia. Amb un bloc marcat, només les seves línies, si el servidor pot |
| `Shift+F6` | Reanomena el nom que hi ha sota el cursor: demana el nom nou, i el canvia a tot arreu on s'usa |
| `Alt+Enter` | Què ofereix fer el servidor aquí -- corregir el problema que hi ha sota el cursor, endreçar les importacions -- en un quadre; trieu-ne una per fer-la |

El que això canvia es canvia a l'editor, mai directament al disc: un fitxer que el canvi toca i que no és obert
s'obre en una finestra pròpia, amb el text canviat i sense desar, de manera que el podeu mirar i desar -- o desfer-ho allà,
un pas per a cada fitxer. Una compleció que necessita una importació també la porta, en el mateix pas de desfer.

Una part ve per si sola mentre escriviu: després d'un `.` s'obre el quadre de noms, i després d'un `(` els paràmetres de la
crida es mostren al costat del cursor i us segueixen d'un a l'altre a mesura que escriviu les comes -- quins caràcters
fan això ho decideix el servidor.

Totes són a *Editor > Servidor de llenguatge* i, amb un clic dret al text, a *Eines del servidor de llenguatge*, amb
*Problemes...* (`Ctrl+Alt+P`), que llista tots els problemes en un quadre perquè en trieu un. Deixar el ratolí sobre una
paraula subratllada també en mostra el missatge. `Ctrl+Shift+I` i `Ctrl+Shift+Space` arriben al Navigator només en un
terminal que parli el protocol de teclat de kitty; en altres, feu servir el menú.

L'opció és desactivada per a un editor nou; *Servidor de llenguatge* a *Opcions > Configuració > Editor/Visualitzador*
l'activa per a tots. Quin servidor s'executa per a quin fitxer ho diu `lsp.ini`, al costat de `navigator.ini`, que
*Opcions > Edita el fitxer de servidors de llenguatge* obre:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Cada secció és una [màscara de fitxers](panels.md#màscares-de-fitxers); la primera que coincideix amb el fitxer tria el servidor.
- `command` és la línia d'ordres del servidor. Buit, o `none`, vol dir que no hi ha servidor per a aquests fitxers.
- `language` és el nom del llenguatge tal com el coneixen els servidors.
- `roots` anomena els fitxers o carpetes que marquen la carpeta superior d'un projecte, cercats des de la carpeta del
  fitxer cap amunt. Un servidor s'inicia una vegada per a cada projecte i és compartit per tots els fitxers que hi ha, i
  s'atura un minut després que es tanqui l'últim fitxer.

El fitxer llista els servidors habituals: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` i `jdtls`. No són part del Navigator: instal·leu els que vulgueu. Un que no
és instal·lat es diu una sola vegada, quan un fitxer el demana per primera vegada. Només s'obren en un servidor els
fitxers del disc; un fitxer en una unitat remota o en un arxiu s'edita com abans.

## Projectes

![Un projecte: l'arbre de la seva carpeta a l'esquerra, dos fitxers en pestanyes, i el text del segon](shots/project.svg)

*Fitxer > Projectes > Obre...* tria una carpeta d'un [arbre](trees.md#canvia-de-directori) i l'obre com a projecte: una
finestra d'editor amb els fitxers de la carpeta en un arbre a l'esquerra i una pestanya per a cada fitxer obert a sobre
del text. La carpeta pot ser al disc o a qualsevol lloc on arribi un plafó, com un servidor SFTP, un arxiu o un
contenidor; un fitxer d'una altra unitat s'obté i es torna a posar en desar-lo, com fa `F4` allà.

| Tecla o ratolí | Què fa |
|---|---|
| `Enter` o un doble clic en un fitxer de l'arbre | L'obre en una pestanya, o en porta endavant la pestanya |
| `Enter` en un directori, `+`, `-` | Obre o tanca la branca |
| `Alt+F1` | Passa entre l'arbre i el text |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | La pestanya següent, la d'abans |
| Un clic en una pestanya | En mostra el fitxer |
| Un clic en el `×` d'una pestanya | La tanca; primer pregunta si el text s'ha canviat |
| Arrossegar una pestanya | La mou al llarg de la franja |
| Un clic dret en una pestanya | *Tanca*, *Tanca-ho tot*, *Tanca les altres* |
| Arrossegar la línia entre l'arbre i el text | Fa l'arbre més ample o més estret; un doble clic el torna on era |
| `Ctrl+R`, `Ctrl+H` a l'arbre | Torna a llegir l'arbre; mostra o amaga els fitxers amb punt |

Cada pestanya conserva el seu propi cursor, bloc, marques i desfer, i `F2`, la cerca i el menú *Editor* actuen sobre la
pestanya mostrada. `Ctrl+F2` desa totes les pestanyes canviades. Tancar la finestra pregunta per cada fitxer canviat per
torn.

*Fitxer > Projectes > Llista...* llista els projectes oberts abans, el més nou primer, com ho fa la llista de fitxers
editats abans (`Space` en fixa un, `Delete` l'oblida). Un projecte s'obre de nou tal com el vau deixar: les pestanyes, la
mostrada, el lloc de cada fitxer, l'amplada de l'arbre i les seves branques obertes. Els cinc últims projectes oberts
també són llistats al final del mateix menú *Projectes*, numerats de `1` a `5`.
