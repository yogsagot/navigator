# Ajuda del Navigator

Navigator és una recreació del gestor de fitxers de dos plafons DOS Navigator per a terminals moderns. Aquestes
pàgines en són el manual: els mateixos fitxers són els que `F1` mostra dins de Navigator.

## Primers passos

La pantalla té una barra de menús a dalt, dos [plafons](panels.md) de fitxers, una [línia d'ordres](console.md) sota
ells, i una barra de tecles a l'última línia que diu què fan les tecles de funció. En un terminal que ho comunica,
mantenir premuda `Alt`, `Ctrl` o `Shift` mostra què fan amb aquesta tecla premuda.

| Tecla | Què fa |
|---|---|
| `Tab` | Canvia entre els plafons |
| `Enter` | Entra en un directori, o obre un fitxer |
| `F3`, `F4` | [Visualitza](viewer.md) o [edita](editor.md) el fitxer |
| `F5`, `F6` | [Copia, o canvia el nom i mou](file-operations.md#copiar-i-moure) |
| `F7` | Crea un directori |
| `F8` | Esborra |
| `F10` | Obre el menú |
| `Ctrl+O` | Mostra la [consola](console.md) darrere de les finestres |
| `Alt+X` | Surt |
| `F1` | Ajuda sobre el que esteu fent; vegeu [Ajuda sobre l'ajuda](help.md) |

Cada ordre és als menús, amb la seva tecla al costat. `Alt+Shift+P` troba una ordre escrivint-ne una part del nom.

![El menú Fitxer obert sota la barra de menús, cada ordre amb la seva tecla](shots/file-menu.svg)

## Contingut

Fitxers i directoris:

- [Plafons](panels.md): moure's, vistes, ordenació, marcar, el plafó d'informació, columnes, el filtre, cerca de
  fitxers i de duplicats, fitxers de llista
- [Operacions amb fitxers](file-operations.md): copiar i moure, canviar el nom, esborrar, desfer, atributs, enllaços,
  dividir i combinar, UU, sumes de verificació, convertir text, obrir amb una altra aplicació, imprimir
- [Arxius](archives.md): els formats, obrir, provar, crear un arxiu i extreure'n
- [Comparació](compare.md): directoris, la finestra Sincronitza, dos fitxers
- [Arbres de directoris](trees.md): l'arbre al costat d'un plafó, canviar de directori, la finestra d'arbre
- [Llocs que no són el disc](drives.md): arxius, servidors, contenidors, volums, imatges de disc, la Paperera
- [Treballar com a root](as-root.md): fer allò per al qual us falta el permís, i l'accés de root
- [Connexions](connections.md): el gestor d'enllaços, contrasenyes, claus de servidor, reenviaments de port, enllaços
  desats
- [Marcadors](bookmarks.md): la llista i les seves tecles

Mirar fitxers i canviar-los:

- [El visualitzador](viewer.md): les seves tecles, obrir un fitxer, pàgines, PDF i imatges, cerca, filtrar línies,
  l'arbre de dades, taules
- [L'editor](editor.md): les seves tecles, obrir un fitxer, blocs, cerca i substitució, anar a una línia, marges,
  ressaltat de sintaxi
- [Macros](macros.md): tecles enregistrades, i les macros de l'editor

Treballar amb Navigator:

- [La línia d'ordres i la consola](console.md): executar ordres, finestres d'ordres, els historials
- [Iniciar Navigator](command-line.md): les opcions de l'ordre `nav`
- [Finestres](windows.md): passar d'una finestra a una altra, dues vistes d'un mateix text, operacions en segon pla,
  desar l'escriptori, la llista de finestres, la paleta d'ordres
- [Quadres de diàleg](dialogs.md): les seves tecles, i triar un fitxer
- [Copiar i enganxar](clipboard.md): les tecles, les eines del porta-retalls, i què fa cada terminal amb elles
- [Configuració](settings.md): cada pàgina d'Opcions > Configuració general
- [Tecles i colors](customizing.md): dreceres de teclat, els colors d'un tema
- [El menú d'usuari i les associacions de fitxers](user-menu.md)
- [Connectors](plugins.md): activar-los, desactivar-los, instal·lar-los i suprimir-los, el catàleg, `nav plugin`

Eines:

- [La calculadora](calculator.md): les seves quatre cares, expressions i tecles
- [Utilitats](utilities.md): l'entorn, la informació del
  sistema, el calendari, la taula de caràcters, SmartPad, el menú del sistema
- [El joc](game.md): les seves tecles, els deu millors, la seva configuració

- [Ajuda sobre l'ajuda](help.md): ajuda allà on sou, i les tecles d'aquesta finestra
