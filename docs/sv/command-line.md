# Starta Navigator

Kommandot är `nav`:

```sh
nav [LEFT] [RIGHT] [options]
```

`LEFT` och `RIGHT` är de kataloger som de två panelerna öppnas i. Med en öppnas båda panelerna där; utan någon
öppnas båda i den aktuella katalogen. Båda kan vara en adress till en annan plats än disken, till exempel
`sftp://user@host/dir` eller `trash:///`, eller en som ett [tillägg](plugins.md) lägger till, som `ftp://host/`; se
[Andra platser än disken](drives.md).

Ett alternativ som anges på kommandoraden gäller bara för den sessionen. Det går före
[inställningarna](settings.md) och skrivs aldrig tillbaka till dem.

## Filer och platser

| Alternativ | Vad det gör |
|---|---|
| `-e FILE`, `--edit FILE` | Öppnar filen i [redigeraren](editor.md) vid starten. Ange det mer än en gång för fler filer. Ett namn som inte finns ännu skapas när du sparar |
| `--config PATH` | Läser och sparar inställningarna i en annan fil än `~/.config/navigator/navigator.ini` |
| `--database PATH` | Sparar historiken och bokmärkena i en annan fil än `~/.local/state/navigator/navigator.db` |
| `--version` | Skriver ut versionen och vilken kopia av Navigator som är installerad, och avslutar |

Filerna som ligger bredvid `navigator.ini` -- [användarmenyn och filassociationerna](user-menu.md),
tangentbindningarna, paletterna -- flyttar inte med `--config`: de stannar i `~/.config/navigator`.

## Färger och tecken

| Alternativ | Vad det gör |
|---|---|
| `--theme NAME` | Använder ett annat färgschema |
| `--list-themes` | Skriver ut namnen på färgschemana, och avslutar |
| `--palette dos` | Visar varje färg så som DOS Navigators VGA-kort visade den, oavsett terminalens eget färgschema |
| `--palette terminal` | Överlåter de sexton färgerna åt terminalens eget färgschema |
| `--reprogram-palette` | Ställer in terminalens sexton färger till DOS färger medan Navigator körs, för en terminal som inte kan få färger på något annat sätt |
| `--colors DEPTH` | Hur många färger terminalen visar: `mono`, `8`, `16`, `256` eller `truecolor`. `auto` går efter `$COLORTERM` och `$TERM` |
| `--glyphs SET` | Vilka tecken terminalens typsnitt ritar: `ascii` ritar ramar med `+` och `-`, `unicode` ritar rutor, `nerd` lägger till en ikon bredvid varje filnamn för ett Nerd Font. `auto` gissar |
| `--marks LOOK` | Hur kryssrutor och alternativknappar ser ut: `dos` är `[X]` och `(•)`, `brackets` är `[✓]` och `(●)`, `boxes` har inga hakparenteser |
| `--charset NAME` | Teckenuppsättningen för en terminal som inte är UTF-8, till exempel `koi8-r`, `cp866` eller `iso8859-2`. Utan det används lokalens |
| `--graphics HOW` | Hur visaren ritar en bild: `kitty`, `sixel`, eller `none` för att visa dess byte. Utan det tillfrågas terminalen |
| `--no-dim-modal` | Låter det som ligger bakom en dialogruta behålla full färg, i stället för att bli blekt; `--dim-modal` slår på det igen |

[Tangenter och färger](customizing.md#färger) berättar mer om teman.

## Språk och riktning

| Alternativ | Vad det gör |
|---|---|
| `--language CODE` | Språket för etiketter och meddelanden, till exempel `lv`, `ru`, `ja` eller `en`. Utan det används inställningarnas *Språk*, annars `$LANG` |
| `--direction auto` | Speglar skärmen när språket skrivs från höger till vänster, till exempel hebreiska eller arabiska. Utan alternativet används inställningarnas *Textriktning*, som från början är detta |
| `--direction rtl` | Speglar skärmen oavsett språk, så att den läses från höger till vänster |
| `--direction ltr` | Speglar aldrig skärmen |
| `--bidi app` | Navigator ordnar själv text som skrivs från höger till vänster innan den skickas. Utan alternativet känns terminalen igen och rätt sätt väljs |
| `--bidi words` | Varje ord som skrivs från höger till vänster skickas omvänt, för en terminal som kitty som vänder på det igen |

Samma val finns på sidan [Gränssnitt](settings.md#gränssnitt) i inställningarna.

## När något går fel

| Alternativ | Vad det gör |
|---|---|
| `--on-error dialog` | Ett oväntat fel visar en dialogruta med detaljerna, och du kan fortsätta |
| `--on-error crash` | Ett oväntat fel avslutar Navigator och skriver ut detaljerna |

I båda fallen läggs felet till i `errors.log`, bredvid databasen: i `~/.local/state/navigator`, eller i den katalog
som `--database` anger. Sidan [System](settings.md#system) i inställningarna har samma val.

## Inuti Navigator

Om du skriver `nav` på Navigators egen kommandorad startas ingen andra kopia: den säger att Navigator redan körs
och att `Ctrl+O` återvänder till den.
