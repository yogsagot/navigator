# Utilitats

## Edita l'entorn

*Utilitats > Edita l'entorn* mostra les variables d'entorn que reben els programes iniciats des de Navigator, i
us deixa canviar-les.

![L'editor de variables d'entorn: les variables en una llista i el valor de la que hi ha sota el cursor](shots/environment.svg)

- *Variables* llista els noms. El valor de la que hi ha sota el cursor és a la línia *Valor*, on el podeu editar.
- *Reanomena* dona un altre nom a la variable.
- *Afegir* afegeix una variable nova.
- *Suprimeix* elimina la variable que hi ha sota el cursor.
- *OK* conserva els canvis; *Cancel·la* els descarta tots.

Els canvis arriben des d'aleshores als programes que Navigator inicia: el visualitzador i l'editor externs, les ordres
del menú d'usuari i l'intèrpret d'ordres de la consola. Duren fins que sortiu de Navigator.

## Informació del sistema

*Utilitats > Informació del sistema* mostra què és la màquina: la *Placa base* i el processador, les *Unitats de disc*,
la *Memòria*, i sota *Altres* el sistema, el nucli, el nom de l'ordinador i quant de temps fa que funciona.

![El quadre Informació del sistema: la placa base, els discs, la memòria i el sistema](shots/system-information.svg)

## Calendari

*Utilitats > Calendari* mostra un mes, amb el dia d'avui marcat. Sota les setmanes, el dia que hi ha sota el cursor
s'escriu amb el format de data de la configuració de [País](settings.md#país).

![La finestra Calendari mostrant el gener de 2026](shots/calendar.svg)

| Tecla | Què fa |
|---|---|
| Fletxes | Es mouen de dia en dia |
| `PgUp`, `PgDn` | El mes anterior i el següent |
| `Ctrl+PgUp`, `Ctrl+PgDn` | L'any anterior i el següent |
| `M`, `Y` | Trien un mes, o un any, d'una llista |
| `T` | Va a avui; també el botó *Vés a la data actual* |
| `C` | Canvia entre l'altre calendari i el gregorià |
| `Esc` | Tanca el calendari |

El menú *Calendari* té les mateixes ordres i dues més. *Tipus de calendari* mostra el mes en un altre calendari,
com l'hebreu, l'islàmic o el persa. *Vista calendari* diu què se'n mostra al costat del mes gregorià:
només el seu mes, el dia escrit en ell sota el mes gregorià, el seu mes amb el dia gregorià
escrit a sota, o els dos mesos un al costat de l'altre.

## Taula de caràcters

`Ctrl+B`, o *Utilitats > Taula de caràcters*, troba un caràcter i l'escriu on és el cursor.

![El quadre Taula de caràcters: els blocs a l'esquerra, els caràcters del llatí bàsic, i el nom i els codis del triat](shots/character-table.svg)

- *Cerca* troba caràcters pel nom, com ara `arrow` o `euro`.
- La llista de l'esquerra tria un grup de caràcters, i la línia que hi ha sota estreny els grups pel nom.
- La graella de la dreta mostra el grup. El caràcter que hi ha sota el cursor es descriu a baix.
- *Insereix* escriu el caràcter, i *Copia* el posa al porta-retalls.

En un terminal configurat amb caràcters ASCII simples, la taula és la *Taula ASCII* de DOS Navigator: 256 caràcters,
amb el codi del que hi ha sota el cursor en decimal i en hexadecimal.

## SmartPad

`Alt+Q`, o *SmartPad* al menú `≡`, obre un bloc de notes que es conserva d'una sessió a la següent. Cada vegada que
s'obre, hi afegeix al final una línia amb la data i l'hora i posa el cursor a sota, de manera que el bloc es llegeix com un registre.
És una finestra d'[editor](editor.md), i es desa sola quan la tanqueu.

## El menú del sistema

El menú `≡`, a l'extrem esquerre de la barra de menús, té el que pertany a Navigator en conjunt.

| Entrada | Què fa |
|---|---|
| *Quant a* | Mostra la versió, la llicència i l'autor |
| *Paleta d'ordres* | Troba qualsevol [ordre](windows.md#paleta-dordres) amb unes quantes de les seves lletres |
| *Redibuixa la pantalla* | Torna a pintar tota la pantalla, per sobre del que un altre programa hi hagi deixat |
| *Descans de la pantalla* | Inicia ara l'estalvi de pantalla |
| *Captura de pantalla*, `Shift+Alt+Ins` | Copia un rectangle de la pantalla al porta-retalls |
| *Pantalla d'usuari*, `Alt+F5` | Mostra la [consola](console.md#la-consola) fins que es prem una tecla |
| *Finestra de sortida*, `Ctrl+O` | Aparta les finestres per escriure a la consola, i les torna |
| *SmartPad*, `Alt+Q` | Obre el [bloc de notes](#smartpad) |
| *Paperera sí/no* | Mostra o amaga la paperera on es deixen caure els fitxers per suprimir-los |
| *Joc*, `Alt+F9` | Obre [el joc](game.md) |

`Alt+X` surt de Navigator. Primer ho pregunta; *No ho preguntis més* a la pregunta, o *Confirma la sortida* a la
pàgina [Confirmacions](settings.md#confirmacions), desactiva la pregunta.
