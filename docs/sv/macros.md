# Makron

Navigator har två sorters makron: tangenter som du spelar in och spelar upp var som helst, och makron som skrivs i en
fil för redigeraren.

## Tangentmakron

Ett tangentmakro är en inspelning av det du skriver. Det finns nio, numrerade 1 till 9, och de sparas från en session
till nästa.

| Tangent | Vad den gör |
|---|---|
| `Ctrl+J` `R` `1` till `9` | Börja spela in i det makrot |
| `Ctrl+J` `R` och valfri siffra, under inspelning | Sluta spela in |
| `Ctrl+J` `1` till `9` | Spela upp det makrot |

Tryck på tangenterna efter varandra: `Ctrl+J`, sedan `R`, sedan siffran. Medan ett makro spelas in visas `>MACRO<`
bredvid klockan.

Allt du skriver spelas in, liksom det du klistrar in, i alla fönster och dialogrutor. Inspelningen kan inte startas
eller stoppas medan en dialogruta är öppen, så öppna rutan efter att du har börjat och stäng den innan du slutar.

Medan ett program körs i konsolen eller i ett kommandofönster går `Ctrl+J` till programmet.

## Redigerarmakron

Ett redigerarmakro är en lista med redigerarkommandon som har ett namn. `Ctrl+J` `0` i [redigeraren](editor.md)
listar makrona för filen som redigeras och spelar upp det du väljer.

Makrona finns i `macros.ini`, som *Alternativ > Konfiguration > Redigera makrofil* öppnar. Ett avsnitt anger vilka
filer dess makron gäller, med masker åtskilda av `;`. Avsnittet `[*]` gäller alla filer.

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

Varje rad i ett makro är något av följande:

| Rad | Vad den gör |
|---|---|
| `PRINT 'text', n` | Skriver texten `n` gånger; `n` kan utelämnas |
| `GOTOXY x, y` | Flyttar markören till kolumn `x` på rad `y`, båda räknade från 0 |
| `GOTOX x`, `GOTOY y` | Flyttar bara till kolumnen, eller bara till raden |
| `MARK n`, `GOTO n` | Sätter markering `n`, från 1 till 9, eller går till den |
| `Command, n` | Kör ett redigerarkommando `n` gånger |

I `PRINT` skrivs text inom enkla citattecken, och `''` inom dem är ett citattecken. Utanför citattecknen är `^M` ett
styrtecken, här `Enter`, och `#13` är ett tecken angivet med sin kod.

Ett kommando skrivs med DOS Navigators namn på det, till exempel `WordLeft`, `MoveUp` eller `DelChar`, eller med dess
namn i `keybindings.ini`, till exempel `word_left`. Ett namn som inte är känt hoppas över, och du får veta vilket.

En rad som börjar med `;` är en kommentar.
