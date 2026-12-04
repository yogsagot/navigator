# Používateľská ponuka a asociácie súborov

## Používateľská ponuka

`F2` otvorí ponuku vašich vlastných príkazov. Navigator hľadá súbor s názvom `.navigator-menu.ini` v adresári
panela a v každom nadradenom adresári; to je *lokálna* ponuka. Ak žiadna nie je, použije *globálnu*,
`menu.ini` v konfiguračnom adresári Navigatora.

![Používateľská ponuka, s ktorou prichádza Navigator: štyri príkazy a päť podponúk](shots/user-menu.svg)

V ponuke `F2` prepína medzi lokálnou a globálnou ponukou a `F4` otvorí zobrazenú ponuku v editore.
Upravujú ich aj *Možnosti > Globálna definícia ponuky* a *Lokálna definícia ponuky*.

### Písanie ponuky

```ini
# A comment
~S~how the file = less !.!

[Archive]
~P~ack this file = tar czf !.tar.gz !.!
-
~L~ist = tar tf !.!
```

- `Caption = command` je položka. Odsadené riadky pod ňou sú ďalšie príkazy tej istej položky.
- `[Name]` začína podponuku a `[Name/Inner]` podponuku v nej.
- Riadok s iba `-` je oddeľovač.
- `~` pred písmenom z neho urobí klávesovú skratku položky. Popis, ktorý začína `F1` až `F12` a medzerou, sa
  volí týmto klávesom.

Tieto zápisy zastupujú súbor pod kurzorom v aktívnom paneli:

| Napíšete | Stane sa |
|---|---|
| `!` | Názov bez prípony |
| `.!` | Prípona s bodkou |
| `!.!` | Celý názov |
| `!\` | Adresár zakončený `/` |
| `!/` | Adresár bez záverečného `/` |
| `!!` | Znak `!` |

To isté so `$` namiesto `!` zastupuje súbor v druhom paneli, takže pre vlastné `$` napíšte `$$`. `%1` je súbor, ktorý uvádza označené
názvy aktívneho panela, a `%2` názvy druhého panela.

`%3` až `%9` sú slová, na ktoré sa spýtate pri spustení položky. Riadok `<Title` dá otázke titulok a
`<=text` vyplní odpoveď, od ktorej sa začne.

Názvy sa v prípade potreby uzatvárajú pre shell, takže ich nedávajte do úvodzoviek. Príkazy bežia
v shelli konzoly, akoby ste ich napísali.

## Asociácie súborov

Päť ďalších súborov v konfiguračnom adresári určuje, ako sa naloží s každým druhom súboru. Každý má sekciu pre každú
masku súborov.

| Súbor | O čom rozhoduje | Upravuje sa z |
|---|---|---|
| `extensions.ini` | Čo spustí `Enter` pre súbor | *Možnosti > Upraviť súbor prípon* |
| `viewers.ini` | Čo spustí `F3` namiesto prehliadača | *Možnosti > Prehliadače* |
| `editors.ini` | Čo spustí `F4` namiesto editora | *Možnosti > Editory* |
| `quickrun.ini` | Čo spustia `Ctrl+Shift+F1` až `Ctrl+Shift+F10` | *Možnosti > Upraviť súbor Quick run* |
| `highlight.ini` | Ako editor a prehliadač farebne zvýraznia súbor a voľby editora preň | *Možnosti > Upraviť súbor zvýraznenia* |

`Alt+F3` vždy použije vlastný prehliadač Navigatora. `Alt+F4` použije program z `editors.ini`, kým `F4` použije vlastný
editor Navigatora, a naopak; pozri [editor](editor.md#otvorenie-súboru). Každý súbor sa pri prvom spustení
Navigatora zapíše s príkladmi. `highlight.ini` je opísaný v časti [Zvýrazňovanie
syntaxe](editor.md#zvýraznenie-syntaxe).
