# Finestres

Els gestors de fitxers, els visualitzadors, els editors i les eines s'obren cadascun en una finestra pròpia a
l'escriptori. El menú *Finestra* les organitza.

## Treballar amb finestres

| Tecla | Què fa |
|---|---|
| `F9` | Va a la finestra següent |
| `Shift+F9` | Va a la finestra anterior |
| `Alt+0` | Llista les finestres |
| `Alt+Z` | Amplia la finestra a tot l'escriptori, i la restaura |
| `Ctrl+F5` | Mou la finestra amb les fletxes, o en canvia la mida amb `Shift` i les fletxes; `Enter` la deixa allà, `Esc` la torna al lloc |
| `Ctrl+F4` | Tanca la finestra |

*Finestra > Mosaic* i *Cascada* organitzen totes les finestres alhora, i *Tanca-ho tot* les tanca totes. Amb el
ratolí, arrossegueu una finestra per la vora superior, canvieu-ne la mida per l'angle inferior dret, i feu clic en una
finestra per portar-la al davant.

Cada finestra té un número, que es mostra a la llista de finestres.

## Dues vistes d'un mateix text

*Finestra > Vista nova*, o *Editor > Fitxer > Vista nova*, obre una segona finestra sobre el text de l'editor que és
al davant. Les dues mostren el mateix text: el que escriviu en una apareix a l'altra, i comparteixen un únic
historial de desfer i un únic desat. Cadascuna té el seu cursor, el seu desplaçament i el seu bloc, de manera que
podeu treballar en dos llocs d'un fitxer llarg alhora.

## Operacions en segon pla

Una còpia, un moviment o una supressió es poden enviar al segon pla amb *Segon pla* al seu quadre de progrés. Un
percentatge a la barra de menús mostra llavors fins on ha arribat, i un `?` que espera una resposta. *Finestra >
Operació en segon pla*, o un clic sobre el percentatge, torna a portar amunt el quadre de progrés; si hi ha més
d'una operació en curs, primer les llista, la més antiga primer, amb el cursor sobre una que espera una resposta.

## Desar l'escriptori

*Opcions > Desa l'escriptori* conserva les finestres que són obertes: cada gestor de fitxers amb els directoris,
vistes i ordenació dels seus plafons, cada editor amb el seu fitxer i posició, cada visualitzador amb el seu fitxer i
posició, cada taula amb el seu registre, la finestra d'arbre, la finestra Volums, la calculadora, el calendari, i on
és cada finestra. *Opcions > Carrega l'escriptori* tanca les finestres obertes ara i hi posa les conservades; el
plafó actiu es manté al directori on és ara, tret que *Conserva el directori* sigui marcat a la pàgina
[Inici](settings.md#inici) de la configuració. Amb *Desa l'escriptori automàticament* marcat allà, l'escriptori es
desa en sortir i es restaura a l'inici següent; els directoris donats a la [línia d'ordres](command-line.md)
guanyen sobre els desats.

## Llista de finestres

`Alt+0`, o *Finestra > Llista*, llista les finestres obertes, la que és al davant primer.

![El quadre Gestor de finestres amb quatre finestres: un editor, un visualitzador, la calculadora i el gestor de fitxers](shots/window-list.svg)

- *OK*, o `Enter`, va a la finestra que hi ha sota el cursor.
- Un dígit va directament a la finestra amb aquest número.
- *Tanca* tanca la finestra que hi ha sota el cursor. La llista continua oberta, de manera que podeu tancar-ne
  diverses.
- *Cancel·la* ho deixa tot com és.

## Paleta d'ordres

`Alt+Shift+P`, o *Paleta d'ordres* al menú `≡`, llista totes les ordres que s'apliquen allà on sou: les entrades dels
menús, entre elles les pròpies de la finestra activa, i les ordres que només una tecla executa. Cadascuna es mostra
amb la seva tecla, i una que ara no es pot executar apareix en gris.

![La paleta d'ordres amb «copy» escrit i les tres ordres que hi coincideixen](shots/command-palette.svg)

Escriviu unes quantes lletres d'una ordre, en ordre, per reduir la llista. `Enter` executa l'ordre que hi ha sota el
cursor, i `Esc` tanca la llista.
