# El menú d'usuari i les associacions de fitxers

## El menú d'usuari

`F2` obre un menú de les vostres pròpies ordres. Navigator cerca un fitxer anomenat `.navigator-menu.ini` al directori
del plafó i a cada directori superior; aquest és el menú *local*. Quan no n'hi ha cap, usa el *global*,
`menu.ini` al directori de configuració de Navigator.

![El menú d'usuari amb què ve Navigator: quatre ordres i cinc submenús](shots/user-menu.svg)

Al menú, `F2` canvia entre el menú local i el global, i `F4` obre a l'editor el que es mostra.
*Opcions > Definició del menú global* i *Definició del menú local* també els editen.

### Escriure un menú

```ini
# A comment
~S~how the file = less !.!

[Archive]
~P~ack this file = tar czf !.tar.gz !.!
-
~L~ist = tar tf !.!
```

- `Caption = command` és un element. Les línies sagnades a sota són més ordres del mateix element.
- `[Name]` inicia un submenú, i `[Name/Inner]` un a dins d'aquest.
- Una línia amb només `-` és un separador.
- Un `~` abans d'una lletra la converteix en la tecla ràpida de l'element. Un títol que comença amb `F1` a `F12` i un espai
  es tria amb aquesta tecla.

Aquests codis representen el fitxer que hi ha sota el cursor al plafó actiu:

| Escriviu | Esdevé |
|---|---|
| `!` | El nom sense l'extensió |
| `.!` | L'extensió, amb el punt |
| `!.!` | El nom complet |
| `!\` | El directori, acabat en `/` |
| `!/` | El directori, sense la `/` final |
| `!!` | Un `!` |

Els mateixos amb `$` en lloc de `!` representen el fitxer de l'altre plafó, de manera que escriviu `$$` per a un `$` vostre. `%1` és un fitxer que llista els noms
marcats del plafó actiu, i `%2` els de l'altre plafó.

`%3` a `%9` són paraules que se us demanen quan l'element s'executa. Una línia `<Title` dona un títol a la pregunta, i
`<=text` omple una resposta de partida.

Els noms s'entrecometen per a l'intèrpret d'ordres allà on cal, de manera que no hi poseu cometes al voltant. Les ordres
s'executen a l'intèrpret d'ordres de la consola, com si les haguéssiu escrit vosaltres.

## Associacions de fitxers

Cinc fitxers més al directori de configuració diuen com es tracta cada tipus de fitxer. Cadascun té una secció per
màscara de fitxer.

| Fitxer | Què decideix | S'edita des de |
|---|---|---|
| `extensions.ini` | Què executa `Enter` per a un fitxer | *Opcions > Edita el fitxer d'extensions* |
| `viewers.ini` | Què executa `F3` en lloc del visualitzador | *Opcions > Visualitzadors* |
| `editors.ini` | Què executa `F4` en lloc de l'editor | *Opcions > Editors* |
| `quickrun.ini` | Què executen `Ctrl+Shift+F1` a `Ctrl+Shift+F10` | *Opcions > Edita el fitxer d'execució ràpida* |
| `highlight.ini` | Com l'editor i el visualitzador acoloreixen un fitxer, i les opcions de l'editor per a ell | *Opcions > Edita el fitxer de ressaltat* |

`Alt+F3` usa sempre el visualitzador propi de Navigator. `Alt+F4` usa el programa de `editors.ini` mentre `F4` usa l'editor
de Navigator, i a la inversa; vegeu [l'editor](editor.md#obrir-un-fitxer). Cada fitxer s'escriu amb exemples
la primera vegada que s'inicia Navigator. `highlight.ini` es descriu a [Ressaltat de
sintaxi](editor.md#ressaltat-de-sintaxi).
