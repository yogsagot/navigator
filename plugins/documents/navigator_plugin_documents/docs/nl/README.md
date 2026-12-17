# Documenten

Met de documents-plugin leest F3 boeken, kantoordocumenten, notebooks, reStructuredText en PDF. Ze openen in de
*Opgemaakte weergave* van de viewer, opgemaakt zoals een HTML-pagina: koppen, alinea's, lijsten, tabellen getekend met
kadertekens, en koppelingen die u kunt volgen. `Shift+F3`, of `Bekijken > Opgemaakte weergave`, gaat terug naar de
eigen bytes van het bestand.

| Bestanden | Wat er wordt getoond |
|---|---|
| `.epub` | Een EPUB-boek: de titel, daarna elk hoofdstuk in leesvolgorde |
| `.docx`, `.docm`, `.dotx`, `.dotm` | Een Word-document: koppen, genummerde lijsten en opsommingen, tabellen, vet en cursief, koppelingen, daarna de voetnoten en eindnoten |
| `.odt`, `.ott` | Een OpenDocument-tekst: koppen, lijsten, tabellen, koppelingen, daarna de notities |
| `.ods`, `.ots` | Een OpenDocument-rekenblad: elk werkblad een kop en een tabel van wat de cellen tonen, hoogstens 2000 rijen en 256 kolommen |
| `.odp`, `.otp` | Een OpenDocument-presentatie: elke dia een kop en de tekst ervan |
| `.fb2`, `.fb2.zip` | Een FictionBook-boek: titel, auteurs, annotatie, daarna de hoofdstukken, gedichten en motto's |
| `.ipynb` | Een Jupyter-notebook: de Markdown-cellen, elke codecel gekleurd in de taal van de kernel, en wat de cel afdrukte |
| `.rst`, `.rest` | Een reStructuredText-pagina: secties, lijsten, tabellen, letterlijke blokken en koppelingen, gelezen door docutils |
| `.pdf` | De tekst van een PDF, pagina voor pagina, gelezen door pypdf. Afbeeldingen worden weggelaten, en `F7` vindt de tekst van een PDF niet, die in het bestand is ingepakt |

Wat een tekstverwerker opmaakt – lettertypen, pagina-einden, afbeeldingen, kolommen – wordt niet getoond; een
afbeelding is haar beschrijving tussen haken, waar ze er een heeft. Een bestand van maximaal 64 MiB opent; alleen de
tekst wordt gelezen.

Een bestand dat niet is wat de naam zegt, of dat beschadigd is, opent als een pagina die zegt waarom. Zo ook een
document dat versleuteld is, of een document waarvan de delen zouden uitpakken tot veel meer dan het bestand bevat.

## Instellingen

*Opties > Instellingen > Documenten* bepaalt of F3 reStructuredText en PDF weergeeft, en welke bestandsnamen elk ervan
neemt, als maskers gescheiden door `;`. Een uitgeschakeld formaat opent als de eigen tekst van het bestand. De
wijzigingen gelden vanaf het volgende bestand dat F3 opent.
