# Dokumenter

Pluginet documents lader F3 læse bøger, kontordokumenter, notesbøger, reStructuredText og PDF. De åbner i fremviserens
*Gengivet visning*, sat op sådan som en HTML-side er: overskrifter, afsnit, lister, tabeller tegnet med rammetegn og
links, du kan følge. `Shift+F3` eller `Vis > Gengivet visning` vender tilbage til filens egne bytes.

| Filer | Hvad der vises |
|---|---|
| `.epub` | En EPUB-bog: dens titel og derefter hvert kapitel i læserækkefølge |
| `.docx`, `.docm`, `.dotx`, `.dotm` | Et Word-dokument: overskrifter, nummererede lister og punktlister, tabeller, fed og kursiv, links og derefter fodnoter og slutnoter |
| `.odt`, `.ott` | En OpenDocument-tekst: overskrifter, lister, tabeller, links og derefter noterne |
| `.ods`, `.ots` | Et OpenDocument-regneark: hvert ark som en overskrift og en tabel over det, cellerne viser, højst 2000 rækker og 256 kolonner |
| `.odp`, `.otp` | En OpenDocument-præsentation: hvert dias som en overskrift og dets tekst |
| `.fb2`, `.fb2.zip` | En FictionBook-bog: titel, forfattere, annotation og derefter dens kapitler, digte og epigrafer |
| `.ipynb` | En Jupyter-notesbog: dens Markdown-celler, hver kodecelle farvet i kernens sprog, og det, cellen udskrev |
| `.rst`, `.rest` | En reStructuredText-side: afsnit, lister, tabeller, ordrette blokke og links, læst af docutils |
| `.pdf` | En PDF's tekst, side for side, læst af pypdf. Billeder udelades, og `F7` finder ikke en PDF's tekst, som er pakket inde i filen |

Det, et tekstbehandlingsprogram sætter op – skrifttyper, sideskift, billeder, spalter – vises ikke; et billede vises
som sin beskrivelse i klammer, hvor det har en. En fil på op til 64 MiB åbner; kun dens tekst læses.

En fil, der ikke er det, dens navn siger, eller som er beskadiget, åbner som en side, der fortæller hvorfor. Det samme
gør et dokument, der er krypteret, eller et, hvis dele ville pakkes ud til langt mere, end filen rummer.

## Indstillinger

*Valg > Indstillinger > Dokumenter* bestemmer, om F3 gengiver reStructuredText og PDF, og hvilke filnavne hvert format
tager, som masker adskilt af `;`. Et format, der er slået fra, åbner som filens egen tekst. Ændringerne gælder fra den
næste fil, F3 åbner.
