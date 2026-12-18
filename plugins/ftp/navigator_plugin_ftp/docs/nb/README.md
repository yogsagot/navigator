# FTP

Utvidelsen FTP åpner filene på en FTP- eller FTPS-tjener i et panel: bla gjennom dem, vis og rediger filer, og kopier dem inn og ut med `F5`. Den trenger ingenting installert: FTP er en del av Python.

## Åpne en tjener

`Verktøy > Kobling > FTP...` (eller *FTP* under *Kobling* i `Alt+F1`/`Alt+F2`-listen) åpner en koblingsbehandler som for de andre protokollene (hjelpesiden *Tilkoblinger*), med én linje til:

- *Krypter med TLS (FTPS)*: avkrysset går økten og dataene over TLS (`ftps://`); uten avkrysning brukes vanlig FTP (`ftp://`). En ny kobling starter uten avkrysning.

Står *Bruker* tom, logges det inn som anonym. Det spørres om et passord når tjeneren vil ha et, og det kan lagres i skrivebordets nøkkelring.

Fra kommandolinjen: `nav ftp://user@host/dir` eller `nav ftps://host/`.

## Hva som virker

Listing, visning, redigering, kopiering inn og ut, oppretting av mapper, endring av navn, sletting og endring av tillatelser virker som på disken. En tjener som lister filene sine med `MLSD`, gir de nøyaktige tidene deres; en eldre tjeners `LIST` leses så godt det lar seg gjøre. En tilkobling som tjeneren bryter, opprettes på nytt.
