# FTP

FTP-pluginnet åbner en FTP- eller FTPS-servers filer i et panel: gennemse dem, vis og rediger filer, og kopiér dem
ind og ud med `F5`. Det kræver intet installeret: FTP er en del af Python.

## Åbne en server

`Værktøjer > Link > FTP...` (eller *FTP* under *Link* i listen fra `Alt+F1`/`Alt+F2`) åbner en linkhåndtering som de
andre protokollers (Hjælps side *Forbindelser*), med én linje mere:

- *Kryptér med TLS (FTPS)*: afkrydset går sessionen og dataene over TLS (`ftps://`); ikke afkrydset almindelig FTP
  (`ftp://`). Et nyt link starter uden afkrydsning.

Et tomt *Bruger* logger ind som anonymous (anonym). En adgangskode spørges om, når serveren vil have en, og kan gemmes
i skrivebordets nøglering.

Fra kommandolinjen: `nav ftp://user@host/dir` eller `nav ftps://host/`.

## Hvad virker

Visning af listen, visning, redigering, kopiering ind og ud, oprettelse af mapper, omdøbning, sletning og ændring af
rettigheder virker som på disken. En server, der viser sine filer med `MLSD`, giver deres nøjagtige tider; en ældre
servers `LIST` læses så godt, det kan lade sig gøre. En forbindelse, som serveren afbryder, oprettes igen.
