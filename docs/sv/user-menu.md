# Användarmenyn och filassociationer

## Användarmenyn

`F2` öppnar en meny med dina egna kommandon. Navigator letar efter en fil med namnet `.navigator-menu.ini` i
panelens katalog och i varje katalog ovanför den; det är den *lokala* menyn. När det inte finns någon används den
*globala*, `menu.ini` i Navigators konfigurationskatalog.

![Användarmenyn som följer med Navigator: fyra kommandon och fem undermenyer](shots/user-menu.svg)

I menyn växlar `F2` mellan den lokala och den globala menyn, och `F4` öppnar den som visas i redigeraren.
*Alternativ > Global menydefinition* och *Lokal menydefinition* redigerar dem också.

### Skriva en meny

```ini
# A comment
~S~how the file = less !.!

[Archive]
~P~ack this file = tar czf !.tar.gz !.!
-
~L~ist = tar tf !.!
```

- `Caption = command` är ett menyalternativ. Indragna rader under det är fler kommandon för samma alternativ.
- `[Name]` börjar en undermeny, och `[Name/Inner]` en undermeny inuti den.
- En rad med bara `-` är en avgränsare.
- `~` före en bokstav gör den till alternativets snabbtangent. En etikett som börjar med `F1` till `F12` och ett
  mellanslag väljs med den tangenten.

Dessa står för filen under markören i den aktiva panelen:

| Du skriver | Det blir |
|---|---|
| `!` | Namnet utan filändelse |
| `.!` | Filändelsen, med sin punkt |
| `!.!` | Hela namnet |
| `!\` | Katalogen, som slutar med `/` |
| `!/` | Katalogen, utan det avslutande `/` |
| `!!` | Ett `!` |

Samma sak med `$` i stället för `!` står för filen i den andra panelen, så skriv `$$` för ett eget `$`. `%1` är en
fil som listar de markerade namnen i den aktiva panelen, och `%2` de i den andra panelen.

`%3` till `%9` är ord som du tillfrågas om när alternativet körs. En rad `<Title` ger frågan en titel, och
`<=text` fyller i ett svar att utgå från.

Namn citeras för skalet där det behövs, så sätt inga citattecken runt dem. Kommandona körs i konsolens skal,
som om du hade skrivit dem.

## Filassociationer

Ytterligare fem filer i konfigurationskatalogen anger hur varje slags fil hanteras. Var och en har en sektion per
filmask.

| Fil | Vad den bestämmer | Redigeras från |
|---|---|---|
| `extensions.ini` | Vad `Enter` kör för en fil | *Alternativ > Redigera tilläggsfil* |
| `viewers.ini` | Vad `F3` kör i stället för visaren | *Alternativ > Visare* |
| `editors.ini` | Vad `F4` kör i stället för redigeraren | *Alternativ > Redigerare* |
| `quickrun.ini` | Vad `Ctrl+Shift+F1` till `Ctrl+Shift+F10` kör | *Alternativ > Redigera quickrun-fil* |
| `highlight.ini` | Hur redigeraren och visaren färgar en fil, och redigerarens alternativ för den | *Alternativ > Redigera färgningsfil* |

`Alt+F3` använder alltid Navigators egen visare. `Alt+F4` använder programmet i `editors.ini` medan `F4` använder
Navigators redigerare, och tvärtom; se [redigeraren](editor.md#öppna-en-fil). Varje fil skrivs med exempel
första gången Navigator startar. `highlight.ini` beskrivs under
[Syntaxfärgning](editor.md#syntaxfärgning).
