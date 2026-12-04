# Dialogrutor

En dialogruta behåller tangentbordet tills du stänger den.

## Tangenter i en dialogruta

| Tangent | Vad den gör |
|---|---|
| `Tab`, `Shift+Tab` | Går till nästa eller föregående kontroll |
| `Alt` och en markerad bokstav | Går till kontrollen med den bokstaven |
| `Enter` | Trycker på standardknappen, den som är markerad med pilar |
| `Esc` | Stänger dialogrutan utan att göra något |
| `Space` | Kryssar i en kryssruta eller väljer en alternativknapp |
| `Down` på en rad med en `↓` bredvid | Öppnar radens historik |
| `F1` | Visar hjälpen för den här dialogrutan |

I en historiklista tar `Enter` en post och `Del` glömmer den.

## Välja en fil

Flera kommandon frågar efter en fil med samma dialogruta: namnet på en rad, och under den filerna och katalogerna
på den plats som visas.

![Dialogrutan Öppna fil: en rad för namnet, katalogerna till vänster och filerna till höger](shots/file-dialog.svg)

- *Namn* är filens namn. Du kan skriva en hel sökväg. Ett namn med `*` eller `?`, eller namnet på en katalog,
  listar de filerna i stället för att välja en.
- *Filer* listar de filer som matchar. Om du skriver bokstäver där hittas ett namn som börjar med dem.
- *Kataloger* listar katalogerna; `Enter` på en av dem går in i den.
- Rutan längst ned visar sökvägen, och storleken och datumet för filen under markören.
- *OK*, eller `Enter` på en fil, väljer den.

`Left` och `Right` flyttar mellan listorna och knapparna.
