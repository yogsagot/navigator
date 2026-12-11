# Språkservere

En språkserver er et program som forstår ett språk -- Python, C, Rust, Go, TypeScript og andre -- og sier hva som er
galt med en tekst mens den skrives. Med *Redigerer > Alternativer > Språkserver* på åpner redigereren teksten på
serveren for filtypen, sender den det du skriver, og understreker det serveren melder om. Med *Linjenumre* på viser et
merke ved siden av nummeret linjen: en feil, en advarsel eller en merknad.

Serveren kjenner også navnene i teksten: hvor hvert er definert, hvor det brukes og hva det er.

| Tast | Hva den gjør |
|---|---|
| `Alt+Down` | Gå til neste problem, rundt til det første; meldingen vises i forbifarten |
| `Alt+Up` | Gå til det forrige |
| `F12` | Gå til der navnet ved markøren er definert, og åpne filen hvis den er en annen -- i et prosjekt (programtillegget *projects*), i en fane i prosjektets vindu; flere steder tilbys i en boks |
| `Shift+F12` | Hvert sted navnet ved markøren brukes, i en boks; velg ett for å gå dit |
| `Ctrl+Alt+Left` | Gå tilbake til der siste `F12` eller referanse ble tatt fra; igjen for den før |
| `Ctrl+Shift+I` | Hva serveren sier om navnet ved markøren -- typen, dokumentasjonen -- ved siden av det, til neste tast |
| `Ctrl+Space` | Navnene som kan stå ved markøren, i en boks under den; å skrive snevrer inn listen, `Enter` setter det valgte inn i stedet for navnet som er begynt på. Et enkelt navn settes inn med en gang |
| `Ctrl+Shift+Space` | Kallet markøren er i: parameterne, den som skrives, uthevet |
| `Ctrl+Alt+L` | Legg teksten ut slik serveren gjør: innrykk, blanke linjer, linjeskift. Med en blokk merket, bare dens linjer, hvis serveren kan |
| `Shift+F6` | Gi navnet ved markøren nytt navn: den spør om det nye navnet, og endrer det overalt det brukes |
| `Alt+Enter` | Hva serveren tilbyr å gjøre her -- rette problemet under markøren, rydde importene -- i en boks; velg ett for å gjøre det |

Det disse endrer, endres i redigereren, aldri rett på disken: en fil endringen når som ikke er åpen, åpnes i et eget
vindu, med teksten endret og ulagret, så du kan se på den og lagre den -- eller angre der, ett trinn for hver fil. En
fullføring som trenger en import, tar den med også, i samme angretrinn.

Noe av det kommer av seg selv mens du skriver: etter en `.` åpnes boksen med navn, og etter en `(` vises kallets
parametere ved siden av markøren og følger deg fra den ene til den neste mens du skriver kommaene -- hvilke tegn som
gjør dette, er serverens valg.

Alle står i *Redigerer > Språkserver* og, med et høyreklikk i teksten, i *Språkserververktøy*, sammen med
*Problemer...* (`Ctrl+Alt+P`), som lister hvert problem i en boks der du velger ett. Å hvile musen på et understreket
ord viser også meldingen. `Ctrl+Shift+I` og `Ctrl+Shift+Space` når Navigator bare i en terminal som snakker kitty-
tastaturprotokollen; ellers bruker du menyen.

Alternativet er av for en ny redigerer; *Språkserver* i *Alternativer > Innstillinger > Språkserver* slår det på
for hver. Hvilken server som kjører for hvilken fil, står i `lsp.ini`, ved siden av `navigator.ini`, som *Alternativer >
Rediger språkserverfil* åpner:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Hver seksjon er en [filmaske](../panels.md#filmasker); den første som passer til filen, velger serveren.
- `command` er serverens kommandolinje. Tom, eller `none`, betyr ingen server for de filene.
- `language` er språkets navn slik servere kjenner det.
- `roots` navngir filene eller mappene som markerer et prosjekts toppmappe, lett etter fra filens mappe og oppover. En
  server startes én gang for hvert prosjekt og deles av hver fil i det, og stoppes ett minutt etter at den siste
  filen er lukket.

Filen lister de vanlige serverne: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` og `jdtls`. De er ikke en del av Navigator: installer de du vil ha. En som
ikke er installert, meldes én gang, når en fil først ber om den. Bare filer på disken åpnes på en server; en fil på en
ekstern stasjon eller i et arkiv redigeres som før.
