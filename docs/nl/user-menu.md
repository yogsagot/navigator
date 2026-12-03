# Het gebruikersmenu en bestandskoppelingen

## Het gebruikersmenu

`F2` opent een menu met uw eigen opdrachten. Navigator zoekt naar een bestand met de naam `.navigator-menu.ini` in
de map van het paneel en in elke map daarboven; dat is het *lokale* menu. Is er geen, dan gebruikt het het
*globale* menu, `menu.ini` in de configuratiemap van Navigator.

![Het gebruikersmenu dat met Navigator wordt meegeleverd: vier opdrachten en vijf submenu's](shots/user-menu.svg)

In het menu wisselt `F2` tussen het lokale en het globale menu, en `F4` opent het getoonde menu in de editor.
*Opties > Globale menudefinitie* en *Lokale menudefinitie* bewerken ze ook.

### Een menu schrijven

```ini
# A comment
~S~how the file = less !.!

[Archive]
~P~ack this file = tar czf !.tar.gz !.!
-
~L~ist = tar tf !.!
```

- `Caption = command` is een item. Ingesprongen regels eronder zijn meer opdrachten voor hetzelfde item.
- `[Name]` begint een submenu, en `[Name/Inner]` een submenu daarbinnen.
- Een regel met alleen `-` is een scheidingslijn.
- `~` voor een letter maakt die letter de sneltoets van het item. Een opschrift dat begint met `F1` tot en met
  `F12` en een spatie, wordt met die toets gekozen.

Deze staan voor het bestand onder de cursor in het actieve paneel:

| U schrijft | Het wordt |
|---|---|
| `!` | De naam zonder extensie |
| `.!` | De extensie, met de punt |
| `!.!` | De hele naam |
| `!\` | De map, eindigend op `/` |
| `!/` | De map, zonder de laatste `/` |
| `!!` | Een `!` |

Dezelfde met `$` in plaats van `!` staan voor het bestand in het andere paneel; schrijf dus `$$` voor een eigen
`$`. `%1` is een bestand met de gemarkeerde namen van het actieve paneel, en `%2` met die van het andere paneel.

`%3` tot en met `%9` zijn woorden waarnaar u wordt gevraagd wanneer het item wordt uitgevoerd. Een regel `<Title`
geeft de vraag een titel, en `<=text` vult een antwoord in om mee te beginnen.

Namen worden voor de shell tussen aanhalingstekens gezet waar dat nodig is, dus zet er zelf geen aanhalingstekens
omheen. De opdrachten draaien in de shell van de console, alsof u ze had getypt.

## Bestandskoppelingen

Nog vijf bestanden in de configuratiemap bepalen hoe elke soort bestand wordt behandeld. Elk heeft een sectie per
bestandsmasker.

| Bestand | Wat het bepaalt | Bewerkt vanuit |
|---|---|---|
| `extensions.ini` | Wat `Enter` voor een bestand uitvoert | *Opties > Extensiebestand bewerken* |
| `viewers.ini` | Wat `F3` uitvoert in plaats van de viewer | *Opties > Viewers* |
| `editors.ini` | Wat `F4` uitvoert in plaats van de editor | *Opties > Editors* |
| `quickrun.ini` | Wat `Ctrl+Shift+F1` tot en met `Ctrl+Shift+F10` uitvoeren | *Opties > Quick run-bestand bewerken* |
| `highlight.ini` | Hoe de editor en de viewer een bestand inkleuren, en de opties van de editor ervoor | *Opties > Highlightbestand bewerken* |

`Alt+F3` gebruikt altijd de eigen viewer van Navigator. `Alt+F4` gebruikt het programma uit `editors.ini` terwijl
`F4` de editor van Navigator gebruikt, en andersom; zie [de editor](editor.md#een-bestand-openen). Elk bestand wordt
met voorbeelden geschreven de eerste keer dat Navigator start. `highlight.ini` wordt beschreven onder
[Syntaxiskleuring](editor.md#syntaxmarkering).
