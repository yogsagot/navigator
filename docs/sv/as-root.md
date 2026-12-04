# Arbeta som root

När ett steg på din disk nekas för att du saknar behörighet kan Navigator göra om det som root. Den frågar efter
ditt lösenord genom `sudo`, eller låter `pkexec` fråga. Lösenordet sparas inte, men root-åtkomsten förblir öppen
några minuter efter sitt senaste steg, och stängs när Navigator avslutas.

## Frågan Som root

När kopiering, flyttning, borttagning, namnbyte, att skapa en katalog eller en länk, ändring av attribut, att spara
i redigeraren eller att läsa en fil nekas, erbjuder meddelandet *Som root*: bredvid *Hoppa över* och *Avbryt* när
det finns fler filer att fortsätta med, som vid kopiering eller borttagning, och annars bara bredvid *Avbryt*.
Välj det, ange ditt lösenord, så görs steget om som root -- och likaså varje senare steg i samma åtgärd, utan att
fråga igen.

Att gå in i en katalog du inte får läsa ställer samma fråga. När den besvaras listar panelen katalogen som root:
dess sökväg visas som `root:///path`, och kopiering, borttagning, visning, redigering och resten fungerar där som
var som helst. Kommandon som skulle köras som du i stället för som root, som *I panel* och *Visa hårdlänkar*, är
gråtonade där. Att gå upp till en katalog du får läsa tar panelen tillbaka till disken.

## Root-åtkomst

*Verktyg > Höj till root-åtkomst* frågar efter lösenordet en gång och håller root-åtkomsten öppen: tills den
stängs öppnas en katalog du inte får läsa som root utan att fråga, och [konsolen](console.md) kör ett rootskal som
följer panelen. Medan den är öppen visas *ROOT* på menyraden bredvid klockan, och på tangentraden när menyraden är
dold eller konsolen visas.

*Verktyg > Stäng root-åtkomst* -- samma menyalternativ, med nytt namn medan root-åtkomsten är öppen -- eller ett
klick på *ROOT* stänger den: panelerna som visade kataloger som root går tillbaka till disken, och konsolen går
tillbaka till ditt eget skal.

Root-åtkomsten stängs också av sig själv när den inte har använts på ett tag, och alltid när Navigator avslutas.

## Inställningar

På sidan [System](settings.md#system) i inställningarna:

- *Root-åtkomst* väljer hur du blir root: *Auto* använder `sudo`, annars `pkexec`; *sudo* och *pkexec* använder
  just det programmet; *Erbjud aldrig* stänger av funktionen. Med *Erbjud aldrig*, eller om inget av programmen är
  installerat, erbjuder ingenting *Som root*.
- *Håll root öppet* är hur många minuter root-åtkomsten förblir öppen efter sitt senaste steg. Med `0` stängs den
  så snart varje åtgärd är klar.

Om Navigator redan körs som root erbjuds ingenting: varje steg är roots.
