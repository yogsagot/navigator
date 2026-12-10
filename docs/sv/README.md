# Hjälp för Navigator

Navigator är en återskapning av den tvåpanelade filhanteraren DOS Navigator för moderna terminaler. De här sidorna
är dess handbok: samma filer är det som `F1` visar inne i Navigator.

## Komma igång

Skärmen har en menyrad överst, två [paneler](panels.md) med filer, en [kommandorad](console.md) under dem och en
tangentrad på den nedersta raden som visar vad funktionstangenterna gör. I en terminal som rapporterar det visar
en nedhållen `Alt`, `Ctrl` eller `Shift` vad tangenterna gör med den tangenten nedtryckt.

| Tangent | Vad den gör |
|---|---|
| `Tab` | Växlar mellan panelerna |
| `Enter` | Går in i en katalog eller öppnar en fil |
| `F3`, `F4` | [Visar](viewer.md) eller [redigerar](editor.md) filen |
| `F5`, `F6` | [Kopierar, eller byter namn och flyttar](file-operations.md#kopiera-och-flytta) |
| `F7` | Skapar en katalog |
| `F8` | Raderar |
| `F10` | Öppnar menyn |
| `Ctrl+O` | Visar [konsolen](console.md) bakom fönstren |
| `Alt+X` | Avslutar |
| `F1` | Hjälp om det du håller på med; se [Hjälp om hjälpen](help.md) |

Varje kommando finns i menyerna, med sin tangent bredvid. `Alt+Shift+P` hittar ett kommando när du skriver en del
av dess namn.

![Menyn Fil öppen under menyraden, varje kommando med sin tangent](shots/file-menu.svg)

## Innehåll

Filer och kataloger:

- [Paneler](panels.md): förflyttning, vyer, sortering, markering, informationspanelen, kolumner, filtret, att
  hitta filer och dubbletter, listfiler
- [Filåtgärder](file-operations.md): kopiera och flytta, byta namn, radera, ångra, attribut, länkar, dela och
  slå ihop, UU, kontrollsummor, konvertera text, öppna med ett annat program, utskrift
- [Arkiv](archives.md): formaten, att öppna, testa, skapa ett arkiv och packa upp ur ett
- [Jämföra](compare.md): kataloger, fönstret Synkronisera, två filer
- [Katalogträd](trees.md): trädet bredvid en panel, byta katalog, trädfönstret
- [Andra platser än disken](drives.md): arkiv, servrar, containrar, volymer, diskavbilder, papperskorgen
- [Arbeta som root](as-root.md): att göra det du saknar behörighet för, och root-åtkomst
- [Anslutningar](connections.md): länkhanteraren, lösenord, värdnycklar, portvidarebefordringar, sparade länkar
- [Bokmärken](bookmarks.md): listan och dess tangenter

Titta på filer och ändra dem:

- [Visaren](viewer.md): dess tangenter, öppna en fil, sidor, PDF-filer och bilder, sökning, filtrering av rader,
  dataträdet, tabeller
- [Redigeraren](editor.md): dess tangenter, öppna en fil, block, sök och ersätt, gå till en rad, marginaler,
  syntaxfärgning
- [Makron](macros.md): inspelade tangenter, och redigerarens makron

Arbeta med Navigator:

- [Kommandoraden och konsolen](console.md): köra kommandon, kommandofönster, historikerna
- [Starta Navigator](command-line.md): alternativen till kommandot `nav`
- [Fönster](windows.md): flytta mellan fönster, två vyer av samma text, åtgärder i bakgrunden, spara
  skrivbordet, fönsterlistan, kommandopaletten
- [Dialogrutor](dialogs.md): deras tangenter, och att välja en fil
- [Kopiera och klistra in](clipboard.md): tangenterna, urklippsverktygen och vad varje terminal gör med dem
- [Inställningar](settings.md): varje sida i Alternativ > Inställningar
- [Tangenter och färger](customizing.md): tangentbindningar, färgerna i ett tema
- [Användarmenyn och filassociationer](user-menu.md)
- [Tillägg](plugins.md): aktivera, inaktivera, installera och ta bort dem, katalogen, `nav plugin`

Verktyg:

- [Kalkylatorn](calculator.md): dess fyra utseenden, uttryck och tangenter
- [Verktyg](utilities.md): miljön, systeminformation, kalendern,
  teckentabellen, SmartPad, systemmenyn
- [Spelet](game.md): dess tangenter, topplistan, dess inställningar

- [Hjälp om hjälpen](help.md): hjälp där du är, och tangenterna i det här fönstret
