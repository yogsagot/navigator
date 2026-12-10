# Projekt

![Ett projekt: mappens träd till vänster, två filer i flikar och den andras text](shots/project.svg)

*Fil > Projekt > Öppna* väljer en mapp ur ett [träd](../trees.md#byt-katalog) och öppnar den som ett projekt: ett
redigerarfönster med mappens filer i ett träd till vänster och en flik för varje öppen fil ovanför texten. Mappen kan
ligga på disken eller var som helst som en panel når, till exempel en SFTP-server, ett arkiv eller en container; en
fil från en annan enhet hämtas och läggs tillbaka när du sparar den, som `F4` gör där.

| Tangent eller mus | Vad den gör |
|---|---|
| `Enter` eller ett dubbelklick på en fil i trädet | Öppna den i en flik, eller ta fram dess flik |
| `Enter` på en katalog, `+`, `-` | Öppna eller stäng grenen |
| `Alt+F1` | Växla mellan trädet och texten |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Nästa flik, den föregående |
| Ett klick på en flik | Visa dess fil |
| Ett klick på en fliks `×` | Stäng den; den frågar först om texten har ändrats |
| Att dra en flik | Flytta den längs raden av flikar |
| Ett högerklick på en flik | *Stäng*, *Stäng alla*, *Stäng alla utom denna* |
| Att dra linjen mellan trädet och texten | Gör trädet bredare eller smalare; ett dubbelklick återställer det |
| `Ctrl+R`, `Ctrl+H` i trädet | Läs in trädet igen; visa eller dölj punktfiler |

Varje flik har sin egen markör, sitt eget block, sina egna markeringar och sin egen ångra-historik, och `F2`, sökning
och menyn *Editor* verkar på den flik som visas. `Ctrl+F2` sparar alla ändrade flikar. När fönstret stängs frågar det
om varje ändrad fil i tur och ordning.

*Fil > Projekt > Lista* listar de projekt som öppnats tidigare, nyaste först, som listan över filer som redigerats
tidigare gör (`Space` fäster ett, `Delete` glömmer det). Ett projekt öppnas igen som du lämnade det: dess flikar, den
som visades, varje fils plats, trädets bredd och dess öppna grenar. De fem senast öppnade projekten listas också sist
i själva menyn *Projekt*, numrerade `1` till `5`.
