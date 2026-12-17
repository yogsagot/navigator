# Dokument

Insticksmodulen documents låter F3 läsa böcker, kontorsdokument, anteckningsböcker, reStructuredText och PDF. De öppnas i visarens *Renderad vy*, utlagda på samma sätt som en HTML-sida: rubriker, stycken, listor, tabeller ritade med ramtecken och länkar som du kan följa. `Shift+F3`, eller `Visa > Renderad vy`, går tillbaka till filens egna byte.

| Filer | Vad som visas |
|---|---|
| `.epub` | En EPUB-bok: dess titel, sedan varje kapitel i läsordning |
| `.docx`, `.docm`, `.dotx`, `.dotm` | Ett Word-dokument: rubriker, numrerade listor och punktlistor, tabeller, fetstil och kursiv, länkar, sedan fotnoterna och slutnoterna |
| `.odt`, `.ott` | En OpenDocument-text: rubriker, listor, tabeller, länkar, sedan noterna |
| `.ods`, `.ots` | Ett OpenDocument-kalkylblad: varje blad en rubrik och en tabell över vad dess celler visar, högst 2000 rader och 256 kolumner |
| `.odp`, `.otp` | En OpenDocument-presentation: varje bild en rubrik och dess text |
| `.fb2`, `.fb2.zip` | En FictionBook-bok: titel, författare, sammanfattning, sedan dess kapitel, dikter och epigrafer |
| `.ipynb` | En Jupyter-anteckningsbok: dess Markdown-celler, varje kodcell färgad i kärnans språk, och det cellen skrev ut |
| `.rst`, `.rest` | En reStructuredText-sida: avsnitt, listor, tabeller, ordagranna block och länkar, läst av docutils |
| `.pdf` | En PDF:s text, sida för sida, läst av pypdf. Bilder utelämnas, och `F7` hittar inte en PDF:s text, som är packad inuti filen |

Det som en ordbehandlare lägger ut – teckensnitt, sidbrytningar, bilder, spalter – visas inte; en bild är dess beskrivning inom hakparenteser, där den har en. En fil på upp till 64 MiB öppnas; bara dess text läses.

En fil som inte är vad dess namn säger, eller som är skadad, öppnas som en sida som säger varför. Detsamma gäller ett dokument som är krypterat, eller ett vars delar skulle packas upp till mycket mer än filen rymmer.

## Inställningar

*Alternativ > Inställningar > Dokument* anger om F3 renderar reStructuredText och PDF, och vilka filnamn vart och ett tar, som masker åtskilda med `;`. Ett format som är avstängt öppnas som filens egen text. Ändringarna gäller från nästa fil som F3 öppnar.
