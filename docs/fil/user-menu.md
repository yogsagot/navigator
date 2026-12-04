# Ang user menu at mga file association

## Ang user menu

Binubuksan ng `F2` ang menu ng sarili mong mga utos. Hinahanap ng Navigator ang file na may pangalang `.navigator-menu.ini` sa
direktoryo ng panel at sa bawat direktoryong nasa itaas nito; iyon ang *lokal* na menu. Kapag wala, ginagamit nito ang *global*,
ang `menu.ini` sa configuration directory ng Navigator.

![Ang user menu na kasama ng Navigator: apat na utos at limang submenu](shots/user-menu.svg)

Sa menu, ang `F2` ay nagpapalit sa pagitan ng lokal at global na menu, at ang `F4` ay nagbubukas sa editor ng ipinapakita.
Ine-edit din ang mga ito ng *Mga opsyon > Depinisyon ng global menu* at *Depinisyon ng lokal menu*.

### Pagsulat ng menu

```ini
# A comment
~S~how the file = less !.!

[Archive]
~P~ack this file = tar czf !.tar.gz !.!
-
~L~ist = tar tf !.!
```

- Ang `Caption = command` ay isang item. Ang mga linyang may indent sa ilalim nito ay karagdagang utos para sa parehong item.
- Ang `[Name]` ay nagsisimula ng submenu, at ang `[Name/Inner]` ng isa sa loob nito.
- Ang linyang `-` lamang ay separator.
- Ang `~` bago ang isang titik ay ginagawa itong hot key ng item. Ang caption na nagsisimula sa `F1` hanggang `F12` at isang espasyo ay pinipili
  ng key na iyon.

Ang mga ito ay kumakatawan sa file sa ilalim ng cursor sa aktibong panel:

| Isinusulat mo | Nagiging |
|---|---|
| `!` | Ang pangalan na walang extension |
| `.!` | Ang extension, kasama ang tuldok nito |
| `!.!` | Ang buong pangalan |
| `!\` | Ang direktoryo, nagtatapos sa `/` |
| `!/` | Ang direktoryo, walang huling `/` |
| `!!` | Isang `!` |

Ang parehong may `$` sa halip na `!` ay kumakatawan sa file sa kabilang panel, kaya isulat ang `$$` para sa sarili mong `$`. Ang `%1` ay file na naglilista
ng mga markadong pangalan ng aktibong panel, at ang `%2` ng sa kabilang panel.

Ang `%3` hanggang `%9` ay mga salitang itatanong sa iyo kapag tumakbo ang item. Ang linyang `<Title` ay nagbibigay ng pamagat sa tanong, at
ang `<=text` ay naglalagay ng sagot na mapagsisimulan.

Ang mga pangalan ay nilalagyan ng panipi para sa shell kung kinakailangan, kaya huwag maglagay ng panipi sa paligid nila. Tumatakbo ang mga utos sa
shell ng console, na parang tinype mo ang mga ito.

## Mga file association

Limang karagdagang file sa configuration directory ang nagsasabi kung paano hinahawakan ang bawat uri ng file. Bawat isa ay may seksyon sa bawat file
mask.

| File | Ano ang tinutukoy nito | Ine-edit mula sa |
|---|---|---|
| `extensions.ini` | Ang pinapatakbo ng `Enter` para sa isang file | *Mga opsyon > I-edit ang extension file* |
| `viewers.ini` | Ang pinapatakbo ng `F3` sa halip na ang viewer | *Mga opsyon > Mga viewer* |
| `editors.ini` | Ang pinapatakbo ng `F4` sa halip na ang editor | *Mga opsyon > Mga editor* |
| `quickrun.ini` | Ang pinapatakbo ng `Ctrl+Shift+F1` hanggang `Ctrl+Shift+F10` | *Mga opsyon > I-edit ang quick run file* |
| `highlight.ini` | Paano kinukulayan ng editor at viewer ang file, at ang mga opsyon ng editor para dito | *Mga opsyon > I-edit ang highlight file* |

Palaging ginagamit ng `Alt+F3` ang sariling viewer ng Navigator. Ginagamit ng `Alt+F4` ang programa ng `editors.ini` habang ang `F4` ay ang sariling
editor ng Navigator, at kabaligtaran; tingnan ang [ang editor](editor.md#pagbubukas-ng-file). Ang bawat file ay isinusulat na may mga halimbawa
sa unang pagsisimula ng Navigator. Ang `highlight.ini` ay inilalarawan sa ilalim ng [Syntax
highlighting](editor.md#syntax-highlighting).
