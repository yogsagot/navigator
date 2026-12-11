# Språkservrar

En språkserver är ett program som förstår ett språk -- Python, C, Rust, Go, TypeScript med flera -- och talar om vad
som är fel i en text medan den skrivs. Med *Editor > Alternativ > Språkserver* påslaget öppnar redigeraren texten på
servern för dess filtyp, skickar det du skriver till den och stryker under det som servern rapporterar. Med
*Radnummer* påslaget visar ett tecken bredvid numret vad som gäller raden: ett fel, en varning eller en anmärkning.

Servern känner också till namnen i texten: var vart och ett definieras, var det används och vad det är.

| Tangent | Vad den gör |
|---|---|
| `Alt+Down` | Gå till nästa problem, runt till det första; dess meddelande visas i förbigående |
| `Alt+Up` | Gå till det föregående |
| `F12` | Gå dit där namnet vid markören definieras, och öppna dess fil om det är en annan -- i ett projekt (tillägget *projects*) i en flik i projektets fönster; flera ställen erbjuds i en dialogruta |
| `Shift+F12` | Varje ställe där namnet vid markören används, i en dialogruta; välj ett för att gå dit |
| `Ctrl+Alt+Left` | Gå tillbaka dit där senaste `F12` eller referens togs ifrån; igen för den före |
| `Ctrl+Shift+I` | Vad servern säger om namnet vid markören -- dess typ, dess dokumentation -- bredvid det, tills nästa tangent |
| `Ctrl+Space` | Namnen som kan stå vid markören, i en ruta under den; när du skriver smalnar listan av, och `Enter` sätter det valda i stället för det påbörjade namnet. Finns det bara ett sätts det in direkt |
| `Ctrl+Shift+Space` | Anropet som markören står i: dess parametrar, med den som skrivs framhävd |
| `Ctrl+Alt+L` | Formatera texten som servern gör: indrag, mellanrum, radbrytningar. Med ett markerat block bara dess rader, om servern kan |
| `Shift+F6` | Byt namn på namnet vid markören: den frågar efter det nya namnet och ändrar det sedan överallt där det används |
| `Alt+Enter` | Vad servern erbjuder att göra här -- rätta problemet under markören, städa importerna -- i en dialogruta; välj ett för att göra det |

Det som dessa ändrar ändras i redigeraren, aldrig direkt på disken: en fil som ändringen når och som inte är öppen
öppnas i ett eget fönster, med texten ändrad och osparad, så att du kan titta på den och spara den -- eller ångra
ändringen där, ett steg för varje fil. En komplettering som behöver en import tar med den också, i samma ångrasteg.

En del kommer av sig själv medan du skriver: efter en `.` öppnas rutan med namn, och efter en `(` visas anropets
parametrar bredvid markören och följer dig från den ena till den andra medan du skriver kommatecknen -- vilka tecken
som gör detta bestämmer servern.

Alla finns i *Editor > Språkserver* och, med ett högerklick i texten, i *Verktyg för språkserver*, tillsammans med
*Problem* (`Ctrl+Alt+P`), som listar alla problem i en dialogruta att välja ett ur. Om du låter muspekaren vila på
ett understruket ord visas också dess meddelande. `Ctrl+Shift+I` och `Ctrl+Shift+Space` når Navigator bara i en
terminal som talar kittys tangentbordsprotokoll; använd annars menyn.

Alternativet är avslaget för en ny redigerare; *Språkserver* i *Alternativ > Inställningar > Språkserver*
slår på det för alla. Vilken server som körs för vilken fil står i `lsp.ini`, bredvid `navigator.ini`, som
*Alternativ > Redigera språkserverfil* öppnar:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Varje avsnitt är en [filmask](../panels.md#filmasker); det första som matchar filen väljer servern.
- `command` är serverns kommandorad. Tom, eller `none`, betyder ingen server för de filerna.
- `language` är språkets namn så som servrar känner det.
- `roots` anger de filer eller mappar som markerar ett projekts översta mapp, och de letas efter från filens mapp och
  uppåt. En server startas en gång för varje projekt och delas av alla filer i det, och stoppas en minut efter att
  dess sista fil har stängts.

Filen listar de vanliga servrarna: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` och `jdtls`. De ingår inte i Navigator: installera dem du vill ha. En
som inte är installerad nämns en gång, när en fil först frågar efter den. Bara filer på disken öppnas på en server;
en fil på en fjärrenhet eller i ett arkiv redigeras som tidigare.
