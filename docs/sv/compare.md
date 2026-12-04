# Jämföra

## Jämför kataloger

*Panel > Jämför kataloger* jämför filerna i de två panelerna efter namn.

![Dialogrutan Jämför kataloger: vad som ska jämföras, och vad som ska göras med filerna som skiljer sig](shots/compare-directories.svg)

- *Jämför storlek*, *Jämför tid*, *Jämför attribut* och *Jämför innehåll* väljer vad som gör att två filer med
  samma namn räknas som lika. Bara *Jämför innehåll* läser filerna, och tar längre tid.
- *Markera* markerar, i varje panel, filerna som saknar motsvarighet i den andra. Att kopiera de markerade filerna
  över uppdaterar den andra katalogen.
- *Avmarkera* tar i stället bort markeringen från de filerna.
- *Fönster, rekursivt* jämför katalogerna med allt inuti dem, och öppnar fönstret Synkronisera.

## Synkronisera

Fönstret Synkronisera listar varje fil som bara finns på ena sidan eller skiljer sig, med vänstra panelens katalog
till vänster. Varje rad har en åtgärd: kopiera till höger, kopiera till vänster, ta bort, eller hoppa över.
Fönstret föreslår en, och menyn *Synkronisera* ändrar den för raden under markören eller för alla rader på en gång.

![Fönstret Synkronisera: tre filer som skiljer sig, var och en med riktningen den skulle kopieras i, och storlekar och datum på båda sidor](shots/synchronize.svg)

- *Synkronisera*, `F5`, utför åtgärderna, och frågar först.
- *Jämför filer*, `Enter` eller `F3`, visar radens två filer sida vid sida.
- *Jämför igen*, `Ctrl+R`, läser båda katalogerna igen.
- *Visa bara vänster*, *Visa bara höger*, *Visa olika* och *Visa identiska* väljer vilka rader som listas.
- *Trädvy*, `Ctrl+T`, listar raderna som ett träd av kataloger.
- *Alternativ* ställer in hur filer jämförs, och en [filmask](panels.md#filmasker) för vilka filer som tas med.

### Alternativ

*Alternativ* i fönstret Synkronisera ställer in vad som jämförs och hur. *OK* jämför båda katalogerna igen.

- *Filmask* väljer de filer som tas med; tom jämför allt. Mönster åtskiljs med `;`. Ett `-` före ett mönster
  utesluter dess filer, och ett `/` efter ett anger kataloger: `*.py;-.git/`.
- *Tider är lika* anger hur nära två tider måste vara: *Exakt, på sekunden*, *Inom 2 sekunder (FAT)* eller *Inom en
  minut (FTP)*.
- *Eller exakt en timme isär* räknar även tider som skiljer sig med en timme som lika, vilket en övergång till
  eller från sommartid gör med en FAT-disk.
- *Asymmetrisk: höger blir en kopia av vänster* föreslår att det som bara finns på höger sida tas bort, och att
  varje fil som skiljer sig kopieras till höger, oavsett vilken som är nyare.

## Jämför filer

*Fil > Jämför filer* visar två filer sida vid sida med skillnaderna markerade. Den tar de två markerade filerna i
den aktiva panelen. Om inga är markerade tar den filen under markören och filen med samma namn i den andra
panelen, eller, när det inte finns någon med det namnet, filen under den andra panelens markör.

![Två versioner av en fil sida vid sida, med ändrade och tillagda rader markerade](shots/compare-files.svg)
