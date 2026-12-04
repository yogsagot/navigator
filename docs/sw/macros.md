# Makro

Navigator ina aina mbili za makro: funguo unazorekodi na kuzicheza tena popote, na makro zilizoandikwa kwenye faili
kwa ajili ya kihariri.

## Makro za funguo

Makro ya funguo ni rekodi ya unachoandika. Zipo tisa, zenye namba 1 hadi 9, na hubaki kuhifadhiwa kutoka kikao kimoja
hadi kingine.

| Kitufe | Kinachofanya |
|---|---|
| `Ctrl+J` `R` `1` hadi `9` | Anza kurekodi kwenye makro hiyo |
| `Ctrl+J` `R` na tarakimu yoyote, wakati wa kurekodi | Acha kurekodi |
| `Ctrl+J` `1` hadi `9` | Cheza makro hiyo |

Bonyeza funguo moja baada ya nyingine: `Ctrl+J`, kisha `R`, kisha tarakimu. Makro inaporekodiwa, `>MACRO<`
huonyeshwa kando ya saa.

Kila unachoandika kinarekodiwa, pamoja na unachobandika, katika dirisha au kisanduku cha mazungumzo chochote.
Kurekodi hakuwezi kuanzishwa wala kusimamishwa wakati kisanduku cha mazungumzo kiko wazi, kwa hiyo fungua kisanduku
baada ya kuanza na kifunge kabla ya kusimamisha.

Wakati programu inaendeshwa kwenye kiweko au kwenye dirisha la amri, `Ctrl+J` huenda kwa programu hiyo.

## Makro za kihariri

Makro ya kihariri ni orodha ya amri za kihariri yenye jina. `Ctrl+J` `0` katika [kihariri](editor.md) huorodhesha
makro za faili inayohaririwa na kucheza ile unayochagua.

Makro ziko katika `macros.ini`, ambayo *Chaguo > Usanidi > Hariri faili ya makro* hufungua. Sehemu hutaja faili
ambazo makro zake ni za, kwa vinyago vilivyotenganishwa na `;`. Sehemu `[*]` ni ya kila faili.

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

Kila mstari wa makro ni mojawapo ya haya:

| Mstari | Kinachofanya |
|---|---|
| `PRINT 'text', n` | Huandika maandishi, mara `n`; `n` inaweza kuachwa |
| `GOTOXY x, y` | Huhamisha kielekezi hadi safu wima `x` ya mstari `y`, zote zikihesabiwa kuanzia 0 |
| `GOTOX x`, `GOTOY y` | Huhamia safu wima peke yake, au mstari peke yake |
| `MARK n`, `GOTO n` | Huweka alama `n`, kutoka 1 hadi 9, au kuiendea |
| `Command, n` | Huendesha amri ya kihariri, mara `n` |

Katika `PRINT`, maandishi huandikwa ndani ya nukuu moja, na `''` ndani yake ni nukuu. Nje ya nukuu `^M` ni herufi ya
udhibiti, hapa `Enter`, na `#13` ni herufi iliyotolewa kwa msimbo wake.

Amri huandikwa kwa jina ambalo DOS Navigator inalipa, kama `WordLeft`, `MoveUp` au `DelChar`, au kwa jina lake katika
`keybindings.ini`, kama `word_left`. Jina lisilojulikana huruka, na unaambiwa ni lipi.

Mstari unaoanza na `;` ni maelezo ya pembeni.
