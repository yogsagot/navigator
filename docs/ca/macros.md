# Macros

El Navigator té dues menes de macro: tecles que enregistreu i reproduïu a qualsevol lloc, i macros escrites en un fitxer
per a l'editor.

## Macros de tecles

Una macro de tecles és un enregistrament del que escriviu. N'hi ha nou, numerades de l'1 al 9, i es conserven d'una
sessió a la següent.

| Tecla | Què fa |
|---|---|
| `Ctrl+J` `R` `1` a `9` | Comença a enregistrar en aquesta macro |
| `Ctrl+J` `R` i qualsevol dígit, mentre s'enregistra | Atura l'enregistrament |
| `Ctrl+J` `1` a `9` | Reprodueix aquesta macro |

Premeu les tecles una darrere l'altra: `Ctrl+J`, després `R`, després el dígit. Mentre s'enregistra una macro, `>MACRO<`
es mostra al costat del rellotge.

Tot el que escriviu s'enregistra, i també el que enganxeu, en qualsevol finestra o quadre de diàleg. No es pot començar ni
aturar l'enregistrament mentre hi ha un quadre de diàleg obert, de manera que obriu el quadre després de començar i
tanqueu-lo abans d'aturar.

Mentre un programa s'executa a la consola o en una finestra d'ordres, `Ctrl+J` va al programa.

## Macros de l'editor

Una macro de l'editor és una llista d'ordres de l'editor amb un nom. `Ctrl+J` `0` a l'[editor](editor.md) llista les
macros del fitxer que s'edita i reprodueix la que trieu.

Les macros són a `macros.ini`, que *Opcions > Configuració > Edita el fitxer de macros* obre. Una secció anomena els
fitxers als quals corresponen les seves macros, amb màscares separades per `;`. La secció `[*]` és per a tots els fitxers.

```ini
[*]
MACRO Date and time
  InsertDate
  PRINT ' '
  InsertTime
ENDMACRO

[*.c;*.h]
MACRO Block
  PRINT '{'^M'}'
  MoveUp
ENDMACRO
```

Cada línia d'una macro és una d'aquestes:

| Línia | Què fa |
|---|---|
| `PRINT 'text', n` | Escriu el text, `n` vegades; `n` es pot ometre |
| `GOTOXY x, y` | Mou el cursor a la columna `x` de la línia `y`, totes dues comptades des de 0 |
| `GOTOX x`, `GOTOY y` | Mou només a la columna, o només a la línia |
| `MARK n`, `GOTO n` | Estableix la marca `n`, de l'1 al 9, o hi va |
| `Command, n` | Executa una ordre de l'editor, `n` vegades |

A `PRINT`, el text s'escriu entre cometes simples, i `''` a dins és una cometa. Fora de les cometes `^M` és un caràcter de
control, aquí `Enter`, i `#13` és un caràcter donat pel seu codi.

Una ordre s'escriu pel nom que li dóna el DOS Navigator, com `WordLeft`, `MoveUp` o `DelChar`, o pel seu nom a
`keybindings.ini`, com `word_left`. Un nom que no es coneix s'omet, i se us diu quin.

Una línia que comença per `;` és un comentari.
