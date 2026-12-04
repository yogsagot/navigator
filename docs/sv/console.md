# Kommandoraden och konsolen

Under panelerna finns en kommandorad, och bakom fönstren finns en konsol: en terminal där ditt skal körs.

## Kommandoraden

Allt du skriver medan en panel har tangentbordet hamnar på kommandoraden. `Enter` kör det i skalet, i den aktiva
panelens katalog, och utdata visas i konsolen.

![Kommandoraden med ”cat s” inskrivet och listan över de två namn som kompletterar det](shots/completion.svg)

| Tangent | Vad den gör |
|---|---|
| `Enter` | Kör kommandot |
| `Ctrl+Enter` | Lägg namnet på filen under markören på raden |
| `Ctrl+E`, `Ctrl+X` | Hämta föregående och nästa kommando |
| `Tab` | Komplettera ordet som skrivs, när raden har text |
| `Esc` | Töm raden |

Medan raden har text redigerar `Left`, `Right`, `Home` och `End` den. `Enter` på ett program i en panel kör det.

Efter ett kommando läser panelerna in sina kataloger igen, och den aktiva panelen följer skalet om kommandot bytte
katalog.

## Konsolen

`Ctrl+O` döljer fönstren och visar konsolen; `Ctrl+O` igen tar tillbaka dem. Medan fönstren är dolda går
tangenterna till skalet, eller till programmet som körs i det.

![Konsolen: två kommandon inskrivna vid skalets prompt, ls -l och git status --short, med sina utdata, och kommandoraden längst ned](shots/console.svg)

`Shift+PgUp` och `Shift+PgDn` rullar bakåt genom det som konsolen har visat, och `Shift+Up` och `Shift+Down` rullar
en rad i taget.

Medan ett program körs i konsolen får det varje tangent, även `F1` och `F10`; avsluta programmet på dess eget sätt
först.

## Ett kommando i ett fönster

Ett kommando kan köras i ett eget fönster, bredvid panelerna, i stället för i konsolen. Börja kommandoraden med
`&`, eller tryck på `Shift+Enter` i stället för `Enter`.

![Ett fjärrskal i ett fönster med titeln ssh backup@files.example.org: serverns hälsning och ett df-kommando med dess utdata](shots/command-window.svg)

Programmet i fönstret får varje tangent utom de som tar fram ett annat fönster. När det avslutas behåller fönstret
sina utdata och dess titel säger hur det slutade; `Esc` eller `Enter` stänger det. Om du stänger fönstret medan
programmet körs avslutas programmet.

*Verktyg > Fjärrskal* öppnar ett skal på en server, i en container eller på en enhet i ett sådant fönster.

## Kör ett kommando

*Fil > Kör systemkommando* frågar efter ett kommando på en rad som delar historik med kommandoraden.

- *I ett fönster* kör det i ett eget fönster, inte i konsolen.
- *Zoomat* öppnar det fönstret över hela skrivbordet.
- *Modal* håller kvar tangentbordet i det fönstret tills det stängs.

## Kommandohistorik

`Alt+F8`, eller *Verktyg > Kommandohistorik*, listar de kommandon du har skrivit, det nyaste sist.

![Dialogrutan Kommandohistorik: sex kommandon, det första markerat som sparat, och knapparna Kör, Infoga, Redigera, Ta bort och Avbryt](shots/command-history.svg)

- *Kör*, eller `Enter`, kör kommandot under markören.
- *Infoga* lägger det på kommandoraden utan att köra det.
- *Redigera* ändrar det i en dialogruta; det ändrade kommandot blir det nyaste.
- *Ta bort*, eller `Del`, tar bort det från historiken.

Det du skriver i listan hamnar på raden *Filter* ovanför den, och listan visar bara de kommandon som innehåller
texten, oavsett skiftläge; `Esc` tömmer den, och det gör även *X* bredvid den.

*Verktyg > Luddig historiksökning*, `Alt+Shift+F8`, söker bland kommandona som skrivits här och i skalet med `fzf`.

## Filhistorik

`Alt+PgDn` listar de filer som visats tidigare och `Alt+PgUp` de filer som redigerats tidigare; de är
*Visningshistorik* och *Redigeringshistorik* i menyn *Verktyg*. *Öppna* öppnar filen under markören igen, och
*Ta bort post* tar bort den från listan.
