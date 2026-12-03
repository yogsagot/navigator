# Macro's

Navigator heeft twee soorten macro: toetsen die u opneemt en overal afspeelt, en macro's die voor de editor in een
bestand zijn geschreven.

## Toetsenmacro's

Een toetsenmacro is een opname van wat u typt. Er zijn er negen, genummerd 1 tot 9, en ze blijven bewaard van de ene
sessie tot de volgende.

| Toets | Wat het doet |
|---|---|
| `Ctrl+J` `R` `1` tot `9` | Beginnen met opnemen in die macro |
| `Ctrl+J` `R` en een willekeurig cijfer, tijdens het opnemen | Het opnemen stoppen |
| `Ctrl+J` `1` tot `9` | Die macro afspelen |

Druk de toetsen na elkaar in: `Ctrl+J`, dan `R`, dan het cijfer. Zolang er een macro wordt opgenomen, staat
`>MACRO<` naast de klok.

Alles wat u typt wordt opgenomen, en ook wat u plakt, in elk venster of dialoogvenster. Het opnemen kan niet worden
gestart of gestopt terwijl er een dialoogvenster open is, dus open het venster nadat u bent begonnen en sluit het
voordat u stopt.

Zolang er een programma draait in de console of in een opdrachtvenster, gaat `Ctrl+J` naar het programma.

## Editormacro's

Een editormacro is een lijst editoropdrachten met een naam. `Ctrl+J` `0` in de [editor](editor.md) geeft de macro's
weer voor het bestand dat wordt bewerkt en speelt de macro af die u kiest.

De macro's staan in `macros.ini`, dat *Opties > Configuratie > Macrobestand bewerken* opent. Een sectie noemt de
bestanden waarvoor de macro's ervan zijn, met maskers gescheiden door `;`. De sectie `[*]` is voor elk bestand.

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

Elke regel van een macro is een van deze:

| Regel | Wat het doet |
|---|---|
| `PRINT 'text', n` | Typt de tekst, `n` keer; `n` mag worden weggelaten |
| `GOTOXY x, y` | Zet de cursor op kolom `x` van regel `y`, beide geteld vanaf 0 |
| `GOTOX x`, `GOTOY y` | Gaat alleen naar de kolom, of alleen naar de regel |
| `MARK n`, `GOTO n` | Zet markering `n`, van 1 tot 9, of gaat ernaartoe |
| `Command, n` | Voert een editoropdracht uit, `n` keer |

In `PRINT` wordt tekst tussen enkele aanhalingstekens geschreven, en `''` daarbinnen is een aanhalingsteken. Buiten
de aanhalingstekens is `^M` een stuurteken, hier `Enter`, en `#13` een teken dat wordt opgegeven met zijn code.

Een opdracht wordt geschreven met de naam die DOS Navigator ervoor heeft, zoals `WordLeft`, `MoveUp` of `DelChar`,
of met de naam ervan in `keybindings.ini`, zoals `word_left`. Een onbekende naam wordt overgeslagen, en u krijgt te
horen welke.

Een regel die begint met `;` is een opmerking.
