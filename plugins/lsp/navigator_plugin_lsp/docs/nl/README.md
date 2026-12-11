# Taalservers

Een taalserver is een programma dat één taal begrijpt -- Python, C, Rust, Go, TypeScript en andere -- en zegt wat er
mis is met een tekst terwijl die wordt geschreven. Met *Editor > Opties > Taalserver* aan opent de editor de tekst op
de server voor dat soort bestand, stuurt hem wat u typt, en onderstreept wat de server meldt. Met *Regelnummers* aan
toont een teken naast het nummer de regel: een fout, een waarschuwing of een opmerking.

De server kent ook de namen in de tekst: waar elke naam is gedefinieerd, waar hij wordt gebruikt, en wat hij is.

| Toets | Wat het doet |
|---|---|
| `Alt+Down` | Naar het volgende probleem gaan, na het laatste weer naar het eerste; de melding ervan verschijnt even |
| `Alt+Up` | Naar het vorige gaan |
| `F12` | Naar de plek gaan waar de naam bij de cursor is gedefinieerd, en het bestand openen als het een ander is -- in een project (plug-in *projects*), in een tabblad van het projectvenster; meerdere plekken worden in een venster aangeboden |
| `Shift+F12` | Elke plek waar de naam bij de cursor wordt gebruikt, in een venster; kies er een om erheen te gaan |
| `Ctrl+Alt+Left` | Teruggaan naar waar de laatste `F12` of verwijzing vandaan kwam; nogmaals voor de vorige |
| `Ctrl+Shift+I` | Wat de server zegt over de naam bij de cursor -- het type, de documentatie -- ernaast, tot de volgende toets |
| `Ctrl+Space` | De namen die bij de cursor kunnen staan, in een venster eronder; typen vernauwt de lijst, `Enter` zet de gekozen naam in plaats van de begonnen naam. Is er maar één, dan gaat die er meteen in |
| `Ctrl+Shift+Space` | De aanroep waarin de cursor staat: de parameters ervan, met de parameter die wordt getypt apart gezet |
| `Ctrl+Alt+L` | De tekst opmaken zoals de server dat doet: inspringingen, spaties, regeleinden. Met een gemarkeerd blok alleen de regels daarvan, als de server dat kan |
| `Shift+F6` | De naam bij de cursor hernoemen: vraagt om de nieuwe naam en wijzigt hem dan overal waar hij wordt gebruikt |
| `Alt+Enter` | Wat de server hier aanbiedt te doen -- het probleem onder de cursor oplossen, de imports opruimen -- in een venster; kies er een om het uit te voeren |

Wat deze wijzigen, wordt in de editor gewijzigd, nooit rechtstreeks op de schijf: een bestand dat de wijziging
bereikt en niet open is, wordt in een eigen venster geopend, met de tekst gewijzigd en niet opgeslagen, zodat u het
kunt bekijken en opslaan -- of het daar ongedaan maken, één stap per bestand. Een aanvulling die een import nodig
heeft, brengt die ook mee, in dezelfde stap voor ongedaan maken.

Een deel komt vanzelf terwijl u typt: na een `.` opent het venster met namen, en na een `(` verschijnen de
parameters van de aanroep naast de cursor en volgen ze u van de ene naar de volgende terwijl u de komma's typt --
welke tekens dit doen, kiest de server.

Ze staan allemaal in *Editor > Taalserver* en, met een rechterklik in de tekst, in *Taalserver-hulpmiddelen*, met
*Problemen* (`Ctrl+Alt+P`), dat elk probleem in een venster weergeeft om er een uit te kiezen. Als de muis op een
onderstreept woord rust, wordt de melding ervan ook getoond. `Ctrl+Shift+I` en `Ctrl+Shift+Space` bereiken Navigator
alleen in een terminal die het toetsenbordprotocol van kitty spreekt; gebruik elders het menu.

De optie staat uit voor een nieuwe editor; *Taalserver* in *Opties > Instellingen > Taalserver* zet haar aan voor
elke editor. Welke server voor welk bestand draait, staat in `lsp.ini`, naast `navigator.ini`, dat *Opties >
Taalserverbestand bewerken* opent:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Elke sectie is een [bestandsmasker](../panels.md#bestandsmaskers); de eerste die bij het bestand past, kiest de server.
- `command` is de opdrachtregel van de server. Leeg, of `none`, betekent geen server voor die bestanden.
- `language` is de naam van de taal zoals servers die kennen.
- `roots` noemt de bestanden of mappen die de bovenste map van een project aangeven, gezocht vanaf de map van het
  bestand omhoog. Een server wordt eenmaal per project gestart en gedeeld door elk bestand daarin, en een minuut nadat
  het laatste bestand is gesloten gestopt.

Het bestand noemt de gangbare servers: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` en `jdtls`. Ze maken geen deel uit van Navigator: installeer de servers
die u wilt. Een server die niet is geïnstalleerd, wordt eenmaal gemeld, wanneer een bestand er voor het eerst om
vraagt. Alleen bestanden op de schijf worden op een server geopend; een bestand op een extern station of in een
archief wordt bewerkt zoals voorheen.
