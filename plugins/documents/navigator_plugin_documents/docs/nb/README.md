# Dokumenter

Documents-utvidelsen lar F3 lese bøker, kontordokumenter, notatbøker, reStructuredText og PDF. De åpnes i visningens
*Gjengitt visning*, lagt ut slik en HTML-side er: overskrifter, avsnitt, lister, tabeller tegnet med rammetegn, og
lenker du kan følge. `Shift+F3`, eller `Vis > Gjengitt visning`, går tilbake til filens egne byte.

| Filer | Hva som vises |
|---|---|
| `.epub` | En EPUB-bok: tittelen, deretter hvert kapittel i leserekkefølge |
| `.docx`, `.docm`, `.dotx`, `.dotm` | Et Word-dokument: overskrifter, nummererte og punktlister, tabeller, fet og kursiv, lenker, deretter fotnotene og sluttnotene |
| `.odt`, `.ott` | En OpenDocument-tekst: overskrifter, lister, tabeller, lenker, deretter notene |
| `.ods`, `.ots` | Et OpenDocument-regneark: hvert ark en overskrift og en tabell over det cellene viser, høyst 2000 rader og 256 kolonner |
| `.odp`, `.otp` | En OpenDocument-presentasjon: hvert lysbilde en overskrift og teksten sin |
| `.fb2`, `.fb2.zip` | En FictionBook-bok: tittel, forfattere, annotasjon, deretter kapitlene, diktene og epigrafene |
| `.ipynb` | En Jupyter-notatbok: Markdown-cellene, hver kodecelle farget etter kjernens språk, og det cellen skrev ut |
| `.rst`, `.rest` | En reStructuredText-side: seksjoner, lister, tabeller, litterale blokker og lenker, lest av docutils |
| `.pdf` | Teksten i en PDF, side for side, lest av pypdf. Bilder utelates, og `F7` finner ikke teksten i en PDF, som er pakket inne i filen |

Det et tekstbehandlingsprogram legger ut – skrifter, sideskift, bilder, spalter – vises ikke; et bilde er beskrivelsen
sin i klammer, der det har en. En fil på opptil 64 MiB åpnes; bare teksten leses.

En fil som ikke er det navnet sier, eller som er skadet, åpnes som en side som forteller hvorfor. Det samme gjør et
dokument som er kryptert, eller et der delene ville pakkes ut til langt mer enn filen inneholder.

## Innstillinger

*Alternativer > Innstillinger > Dokumenter* bestemmer om F3 gjengir reStructuredText og PDF, og hvilke filnavn hver av
dem tar, som masker skilt med `;`. Et format som er slått av, åpnes som filens egen tekst. Endringene gjelder fra neste
fil F3 åpner.
