# Menuya bikarhêner û girêdanên pelan

## Menuya bikarhêner

`F2` menuyeke fermanên we yên xwe vedike. Navigator li pelekî bi navê `.navigator-menu.ini` di peldanka panelê û di her peldankeke jorîn de digere; ew menuya *herêmî* ye. Gava tune be ya *giştî* bi kar tîne, `menu.ini` di peldanka mîhengên Navigator de.

![Menuya bikarhêner a ku Navigator pê tê: çar ferman û pênc binemenu](shots/user-menu.svg)

Di menuyê de, `F2` di navbera menuya herêmî û ya giştî de diguherîne, û `F4` ya ku tê nîşandan di edîtorê de vedike. *Vebijark > Menuya giştî* û *Menuya herêmî* jî wan diguherînin.

### Nivîsandina menuyekê

```ini
# A comment
~S~how the file = less !.!

[Archive]
~P~ack this file = tar czf !.tar.gz !.!
-
~L~ist = tar tf !.!
```

- `Caption = command` tomarek e. Rêzên bi şûnvekirî li binê wê fermanên din ên heman tomarê ne.
- `[Name]` binemenuyekê dest pê dike, û `[Name/Inner]` yeke di hundirê wê de.
- Rêzeke ku tenê `-` heye veqetandek e.
- `~` li ber tîpekê wê dike bişkojka bilez a tomarê. Sernavê ku bi `F1` heta `F12` û valahiyekê dest pê dike bi wê bişkojkê tê hilbijartin.

Ev li şûna pelê di bin nîşankerê de di panela çalak de ne:

| Hûn dinivîsin | Dibe |
|---|---|
| `!` | Nav bêyî paşgira wî |
| `.!` | Paşgir, bi xala xwe |
| `!.!` | Navê tevahî |
| `!\` | Peldank, bi `/` diqede |
| `!/` | Peldank, bêyî `/` ya dawî |
| `!!` | `!` yek |

Heman bi `$` li şûna `!` li şûna pelê di panela din de ne, ji ber vê ji bo `$` ya xwe `$$` binivîsin. `%1` pelek e ku navên nîşankirî yên panela çalak lîste dike, û `%2` yên panela din.

`%3` heta `%9` peyvên ku gava tomar dixebite tên pirsîn in. Rêza `<Title` sernavekê dide pirsê, û `<=text` bersivekê tije dike ku jê dest pê bike.

Nav li gorî hewcedariyê ji bo shêlê têne quote kirin, ji ber vê li dora wan quote nenivîsin. Ferman di shêla konsolê de dixebitin, mîna ku we nivîsandibin.

## Girêdanên pelan

Pênc pelên din di peldanka mîhengan de dibêjin ku her cureyê pelê çawa tê birêvebirin. Her yek ji bo her maskeya pelan beşekê heye.

| Pel | Çi diyar dike | Ji ku tê guherandin |
|---|---|---|
| `extensions.ini` | `Enter` ji bo pelekî çi dixebitîne | *Vebijark > Pelê paşgiran* |
| `viewers.ini` | `F3` li şûna nîşanderê çi dixebitîne | *Vebijark > Nîşander* |
| `editors.ini` | `F4` li şûna edîtorê çi dixebitîne | *Vebijark > Edîtor* |
| `quickrun.ini` | `Ctrl+Shift+F1` heta `Ctrl+Shift+F10` çi dixebitînin | *Vebijark > Pelê xebitandina bilez* |
| `highlight.ini` | Edîtor û nîşander pelekî çawa rengîn dikin, û vebijarkên edîtorê ji bo wî | *Vebijark > Pelê ronîkirinê* |

`Alt+F3` her tim nîşandera Navigator bi kar tîne. `Alt+F4` bernameya `editors.ini` bi kar tîne gava `F4` edîtora Navigator bi kar tîne, û berevajî; li [edîtorê](editor.md#vekirina-pelekê) binêrin. Her pel yekem car ku Navigator dest pê dike bi mînakan tê nivîsandin. `highlight.ini` li binê [Ronîkirina hevoksaziyê](editor.md#rengkirina-hevoksaziyê) tê şirovekirin.
