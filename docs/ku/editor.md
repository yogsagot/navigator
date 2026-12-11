# Edîtor

`F4` pelê di bin nîşankerê de di edîtorê de vedike. Her ferman di menuya *Edîtor* de jî heye, ku dema edîtorek vekirî be li ser rêza menuyê ye.

![Edîtor li ser pelekî Python: nivîs rengkirî, û rêz, stûn, dawiya rêzê û kodkirin li ser çarçoveya jêrîn](shots/editor.svg)

## Bişkojk

| Bişkojk | Çi dike |
|---|---|
| `F2` | Tomar dike |
| `Shift+F2` | Bi navekî din tomar dike |
| `Ctrl+F4` | Edîtorê digire; heke nivîs hatibe guhertin berî wê dipirse |
| `Alt+Backspace` | Vedigerîne |
| `Alt+Shift+Backspace` | Dîsa dike |
| `Ctrl+Y` | Rêzê jê dibe |
| `Ctrl+Backspace` | Peyva li çepê jê dibe |
| `Ctrl+N` | Rêzekê datîne |
| `F7`, `Ctrl+F7` | [Lêgerîn û guhertin](#lêgerîn-û-guhertin) |
| `Alt+G` | [Çûna rêzekê](#çûna-rêzekê) |
| `Alt+PgUp` | Pelên ku berê hatine guhertin lîste dike |

## Vekirina pelekê

| Bişkojk an tomar | Çi vedike |
|---|---|
| `F4` | Pelê di bin nîşankerê de |
| `Alt+F4`, `Ctrl+K`, *Pel > Guherîn > Bi edîtora din* | Pelê di bin nîşankerê de di edîtora din de: li jêr binêre |
| `Shift+F4`, *Pel > Guherîn > Pelê nû biguherîne* | Pelekî ku tu di [qutiya pelan](dialogs.md#hilbijartina-pelekê) de bi nav dikî. Navekî ku hê tune be dema tomar bikî tê çêkirin |
| *Pel > Guherîn > Veke* | Pelekî ku tu di qutiya pelan de hildibijêrî, bêyî rêveberê pelan. Navekî ku hê tune be dema tomar bikî tê çêkirin |
| `Alt+PgUp` | Pelek ji lîsteya pelên ku berê hatine guhertin |

`F4` edîtora Navigator bi kar tîne, û *Bi edîtora din* bernameyeke din: ya ku `editors.ini` ji bo pelê dide ([girêdanên pelan](user-menu.md#girêdanên-pelan)), an na lîsteyek ji edîtorên di termînalê de saz kirî, wekî `vim` an `nano`, û ya tu hildibijêrî di paceyeke xwe de dixebite. Dema *Edîtora hundirîn* di rûpela [Pergal](settings.md#pergal) a mîhengan de nîşankirî nebe, herdu bişkojk cih diguherin: `F4` bernameya `editors.ini` dimeşîne, an na `$EDITOR`, û *Bi edîtora din* edîtora Navigator bi kar tîne. `Ctrl+K` ji bo wê ye ku gelek rêveberên paceyan termînalê bi `Alt+F4` digirin.

`F4` li ser peldankekê [taybetiyên pelê](file-operations.md#taybetiyên-pelan) vedike.

Pelê ku berê hatibe guhertin li cihê ku te hiştibû vedibe.

## Blok û pano

`Shift` bigire dema nîşankerê dixebitînî, an bi mişkê bikişîne, da ku blokekê nîşan bikî.

| Bişkojk | Çi dike |
|---|---|
| `Ctrl+Ins`, `Ctrl+C` | Blokê kopî dike |
| `Shift+Del`, `Ctrl+X` | Blokê jê dike |
| `Shift+Ins`, `Ctrl+V` | Pê ve dike |
| `Ctrl+Del` | Blokê jê dibe |
| `Alt+Shift+I`, `Alt+Shift+O` | Blokê tê de dibe û ji tê derdixe |
| `Alt+Shift+U`, `Alt+Shift+L` | Blokê dike tîpên mezin, tîpên biçûk |
| `Alt+T` | Rêzên blokê rêz dike |
| `Alt+H` | Blokê vedişêre an nîşan dide |

[Kopîkirin û pêvekirin](clipboard.md) rave dike ka kîjan bişkojkên kopîkirin û pêvekirinê di kîjan termînalê de dixebitin.

Binmenuya *Vebijark* tevgera vê paceyê diguherîne, wekî tê-dabirina bixweber, hejmarên rêzan û rengkirina hevoksaziyê. Ya edîtora nû pê dest pê dike di rûpela [Edîtor/Nîşander](settings.md#edîtornîşander) a mîhengan de tê danîn.

## Lêgerîn û guhertin

`F7` nivîsê dibîne û `Ctrl+F7` dewsa wê diguherîne. `Shift+F7` lêgerîna dawîn dubare dike, bi guhertinê jî.

Qutî bi texmînekê dest pê dike ka tu li çi digerî: nivîsa nîşankirî heke di yek rêzê de be, an na peyva di bin nîşankerê de.

![Qutiya Guhertinê ya edîtorê: nivîsa lêgerînê, nivîsa nû, vebijark, alî, qad û destpêk](shots/editor-replace.svg)

- *Lêgerîn* nivîsa lêgerînê ye. `Down` li ser rêzê dîroka lêgerînên berê vedike.
- *Nivîsa nû*, dema tê guhertin, ya ku dikeve dewsa wê ye.

### Vebijark

- *Mezin/biçûk cuda* tîpên mezin ji yên biçûk cuda dike.
- *Tenê peyvên temam* matchekê ku beşek ji peyveke dirêjtir e derbas dike.
- *Dema guhertinê bipirse* berî her guhertinê dipirse: *Erê*, *Na*, *Hemû* ji bo vê û her yeka paşê, an *Betal*.

### Li ku bigere

- *Alî*: *Şandin* ber bi dawiya nivîsê, an *Paş* ber bi destpêka wê.
- *Qad*: *Hemû nivîs* tevahiya nivîsê digere, *Nivîsa hilbijartî* tenê blokê nîşankirî.
- *Destpêk*: *Ji destpêkê* ji destpêka qadê dest pê dike, *Ji nîşankerê* ji nîşankerê.

### Guhertin

*OK* yekem hevhatinê diguherîne. *Hemû guherîne* hemûyan diguherîne, û dibêje çend hatin guhertin. Her guhertin bi tena serê xwe dikare were vegerandin.

### Benda lêgerînê

`Ctrl+F` û `Ctrl+R` li şûna qutiyê bendekê di nav paceya edîtorê de vedikin. Dema tu dinivîsî dibîne, her hevhatina li ser dîmenderê ronî dike, û dikare bi bêjeya birêkûpêk bigere.

## Çûna rêzekê

![Qutiya Here rêzê bi 120, hejmara ku te herî dawî nivîsî, di rêza xwe de](shots/go-to-line.svg)

`Alt+G` hejmareke rêzê dipirse û nîşankerê dibe wê rêzê. Rêz ji 1 têne hejmartin. Qutî bi hejmara ku te herî dawî nivîsî vedibe.

## Kenar

![Qutiya Kenarên formatê: kenarê çepê 0, kenarê rastê 72 û tê-dabirina paragrafê 4](shots/margins.svg)

*Edîtor > Paragraf > Kenar* sê hejmarên ku formatkirina paragrafê di navbera wan de dixebite datîne. Tenê ji bo vê paceya edîtorê derbas dibin; nirxên destpêkê ji sazkirina edîtorê tên.

- *Kenarê çepê* stûna ku her rêz jê dest pê dike ye.
- *Kenarê rastê* stûna dawîn e ku rêzek dikare pê bigihîje.
- *Paragraf* stûna ku rêza yekem a paragrafê jê dest pê dike ye.

Da ku paragrafekê format bikî, wê wekî blokê nîşan bike û `Alt+J` bitikîne da ku rast bike, `Alt+L` da ku bi kenarê çepê ve bike, `Alt+R` bi yê rastê ve, an `Alt+C` da ku bike navîn. Tevahiya blokê wekî yek paragraf tê dîtin.

## Rengkirina hevoksaziyê

Edîtor û nîşander nivîsa bernameyekê, rûpeleke webê, pelekî veavakirinê û gelekên din bi ya ku her beş e rengîn dikin. Rengkirina pelê bi navê wî di `highlight.ini` de tê diyar kirin, û ji bo skrîptekî bê dawiya nas bi rêza wî ya yekem, wekî `#!/bin/sh`: *Vebijark > Pelê ronîkirinê* wî pelî di edîtorê de vedike.

```ini
[*.conf]
lexer = ini

[*.txt]
lexer = none
autowrap = on
right_margin = 72
```

- Her beş [maskeya pelan](panels.md#maskên-pelan) e. Beşa yekem a bi pelê re li hev tê û `lexer` dide zimên hildibijêre; pelê ku tu beş nagire ji Pygments re tê hiştin da texmîn bike.
- `lexer` navê zimên e, wekî Pygments dide (`python3 -m pygments -L lexers` wan lîste dike). `none` tiştekî rengîn nake; `auto` dihêle Pygments ji nav û naverokê texmîn bike.
- Beşek dikare vebijarkên edîtorê jî ji bo wan pelan deyne, bi navên ku di beşa `[editor]` a `navigator.ini` de hene: `auto_indent`, `insert_tabs`, `line_numbers`, `soft_wrap`, `autowrap`, `right_margin`, `line_ending` û yên din. Her yek ji beşa yekem a li hev tê û wê datîne tê. Şiroveyên pelê bi xwe hemûyan lîste dikin. Pelê ku berê hatibe guhertin vebijarkên ku pê re hiştibû diparêze.

Ji bo paceyekê, *Edîtor > Cureyê pelê* (`Ctrl+Shift+H`) zimanekî din hildibijêre, û *Edîtor > Vebijark > Rengkirina hevoksaziyê* rengkirinê vedike û digire. Reng yên temayê ne.
