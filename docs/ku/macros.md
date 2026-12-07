# Makro

Navigator du cureyên makroyan hene: bişkojkên ku tomar dikî û li her derê dilîzî, û makroyên ku ji bo edîtorê di pelekê de têne nivîsandin.

## Makroyên bişkojkan

Makroya bişkojkan tomarkirina tiştê ye ku tu dinivîsî. Neh hene, ji 1 heta 9 hejmartî, û ji danişînekê bi danişîna din re têne parastin.

| Bişkojk | Çi dike |
|---|---|
| `Ctrl+J` `R` `1` heta `9` | Tomarkirinê di wê makroyê de dest pê dike |
| `Ctrl+J` `R` û her hejmarek, dema tomar dibe | Tomarkirinê disekinîne |
| `Ctrl+J` `1` heta `9` | Wê makroyê dilîze |

Bişkojkan li pey hev bitikîne: `Ctrl+J`, paşê `R`, paşê hejmar. Dema makro tê tomarkirin, `>MACRO<` li kêleka demjimêrê tê nîşandan.

Her tiştê ku tu dinivîsî tê tomarkirin, û tiştê ku tu pê ve dikî jî, di her paceyê an qutiya diyalogê de. Gava qutiyeke diyalogê vekirî be tomarkirin nayê destpêkirin û nayê sekinandin, ji ber vê qutiyê piştî destpêkirinê veke û berî sekinandinê bigire.

Dema bernameyek di konsolê de an di paceya fermanê de dixebite, `Ctrl+J` diçe bernameyê.

## Makroyên edîtorê

Makroya edîtorê lîsteyeke fermanên edîtorê ye ku navek heye. `Ctrl+J` `0` di [edîtorê](editor.md) de makroyên ji bo pelê tê guherandin lîste dike û ya tu hildibijêrî dilîze.

Makro di `macros.ini` de ne, ku *Vebijark > Veavakirin > Pelê makroyan* vedike. Beşek navê pelên ku makroyên wê ji bo wan in dide, bi maskeyên ku bi `;` têne cuda kirin. Beşa `[*]` ji bo her pelî ye.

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

Her rêzeke makroyekê yek ji van e:

| Rêz | Çi dike |
|---|---|
| `PRINT 'text', n` | Nivîsê `n` car dinivîse; `n` dikare neyê nivîsandin |
| `GOTOXY x, y` | Nîşankerê dibe stûna `x` ya rêza `y`, herdu ji 0 têne hejmartin |
| `GOTOX x`, `GOTOY y` | Tenê dibe stûnê, an tenê dibe rêzê |
| `MARK n`, `GOTO n` | Nîşana `n` datîne, ji 1 heta 9, an diçe wê |
| `Command, n` | Fermanekê edîtorê `n` car dimeşîne |

Di `PRINT` de nivîs di nav gotinên tekane de tê nivîsandin, û `''` di nav wan de gotineke tekane ye. Li derveyî gotinan `^M` tîpeke kontrolê ye, li vir `Enter`, û `#13` tîpeke bi koda wê dayî ye.

Ferman bi navê ku DOS Navigator daye wê tê nivîsandin, wekî `WordLeft`, `MoveUp` an `DelChar`, an bi navê wê yê di `keybindings.ini` de, wekî `word_left`. Navê nenas tê derbaskirin, û ji te re tê gotin kîjan e.

Rêza ku bi `;` dest pê dike şirove ye.
