# Uživatelská nabídka a asociace souborů

## Uživatelská nabídka

`F2` otevře nabídku vašich vlastních příkazů. Navigator hledá soubor s názvem `.navigator-menu.ini` v adresáři
panelu a v každém adresáři nad ním; to je *lokální* nabídka. Když žádný není, použije *globální* nabídku,
`menu.ini` v konfiguračním adresáři Navigatoru.

![Uživatelská nabídka dodávaná s Navigatorem: čtyři příkazy a pět podnabídek](shots/user-menu.svg)

V nabídce `F2` přepíná mezi lokální a globální nabídkou a `F4` otevře právě zobrazenou nabídku v editoru. Upravit
je lze také položkami *Volby > Globální menu* a *Lokální menu*.

### Psaní nabídky

```ini
# A comment
~S~how the file = less !.!

[Archive]
~P~ack this file = tar czf !.tar.gz !.!
-
~L~ist = tar tf !.!
```

- `Caption = command` je položka. Odsazené řádky pod ní jsou další příkazy téže položky.
- `[Name]` začíná podnabídku a `[Name/Inner]` podnabídku uvnitř ní.
- Řádek obsahující jen `-` je oddělovač.
- `~` před písmenem z něj udělá horkou klávesu položky. Popisek, který začíná `F1` až `F12` a mezerou, se volí
  touto klávesou.

Následující zápisy zastupují soubor pod kurzorem v aktivním panelu:

| Napíšete | Změní se na |
|---|---|
| `!` | Název bez přípony |
| `.!` | Příponu i s tečkou |
| `!.!` | Celý název |
| `!\` | Adresář, zakončený `/` |
| `!/` | Adresář bez koncového `/` |
| `!!` | Znak `!` |

Tytéž zápisy s `$` místo `!` zastupují soubor v druhém panelu, takže vlastní `$` napište jako `$$`. `%1` je soubor,
který obsahuje seznam označených názvů aktivního panelu, a `%2` názvů druhého panelu.

`%3` až `%9` jsou slova, na která se budete dotázáni, když se položka spustí. Řádek `<Title` dá otázce titulek a
`<=text` předvyplní odpověď, od které se začne.

Názvy se pro shell uzavřou do uvozovek tam, kde je to potřeba, proto je do uvozovek nedávejte. Příkazy běží
v shellu konzole, jako byste je napsali sami.

## Asociace souborů

Pět dalších souborů v konfiguračním adresáři určuje, jak se zachází s jednotlivými druhy souborů. Každý má oddíl
pro každou masku souborů.

| Soubor | Co určuje | Upravuje se z |
|---|---|---|
| `extensions.ini` | Co pro soubor spustí `Enter` | *Volby > Soubor přípon* |
| `viewers.ini` | Co `F3` spustí místo prohlížeče | *Volby > Prohlížeče* |
| `editors.ini` | Co `F4` spustí místo editoru | *Volby > Editory* |
| `quickrun.ini` | Co spustí `Ctrl+Shift+F1` až `Ctrl+Shift+F10` | *Volby > Soubor rychlého spuštění* |
| `highlight.ini` | Jak editor a prohlížeč obarví soubor, a volby editoru pro něj | *Volby > Soubor zvýraznění* |

`Alt+F3` vždy použije vlastní prohlížeč Navigatoru. `Alt+F4` použije program z `editors.ini`, zatímco `F4` použije
editor Navigatoru, a naopak; viz [editor](editor.md#otevření-souboru). Každý soubor se při prvním spuštění Navigatoru
zapíše s příklady. `highlight.ini` je popsán v části [Zvýrazňování
syntaxe](editor.md#zvýraznění-syntaxe).
