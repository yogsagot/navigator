# Taggar

Insticksprogrammet för taggar låter dig tagga filer och kataloger med egna ord (”arbete”, ”fakturor”, ”att läsa”)
och hitta dem igen efter tagg. Taggarna är samma som KDE:s Dolphin använder: de lagras med varje fil i dess utökade
attribut `user.xdg.tags`, så en tagg som satts i Navigator syns i Dolphin och tvärtom, och de följer med filen när
den kopieras eller flyttas till samma sorts disk.

## Visa taggar

- Ett taggat namn har en `•` efter sig i panelerna.
- Rutan *Kolumninställningar* (`Alt+K`) har en kolumn *Taggar* för den detaljerade vyn, avstängd från början, som
  listar varje fils taggar.
- `Alt+B` (sorteringsordning) har *efter taggar*: taggade filer först, grupperade efter sina taggar, otaggade sist.

## Tagga filer

Välj filerna (eller ställ markören på en) och välj `Verktyg > Insticksprogram > Taggar (nyckelord) > Tagga...`,
eller *Taggar...* i panelens högerklicksmeny (under *Insticksprogram*). Rutan visar de taggar som alla filerna har
gemensamt, åtskilda med kommatecken. Ändra dem och tryck `Enter`:

- en tagg du lägger till läggs till på varje vald fil;
- en tagg du tar bort tas bort från varje vald fil;
- varje fils övriga taggar lämnas orörda.

Tömmer du raden tas de gemensamma taggarna bort. En tagg kan inte innehålla kommatecken.

Taggar skrivs på samma sätt som filattribut (`Alt+E`), så ett insticksprogram som skyddar dina filer kan vägra, och
*Som root* erbjuds där du saknar behörighet. `Fil > Ångra` (`Ctrl+Z`) återställer taggarna som de var.

## Sök efter tagg

`Verktyg > Insticksprogram > Taggar (nyckelord) > Sök efter tagg...` frågar efter en tagg och listar varje fil och
katalog under panelens katalog som har den, oavsett skiftläge (`Red` hittar `red`). Listan är en lista över hittade
filer: arbeta med filerna som i vilken panel som helst, och `..` tar dig tillbaka.

## Var taggar fungerar

Bara för filer på den här datorns disk, och bara där filsystemet lagrar utökade attribut. Linux:s vanliga filsystem
gör det (ext4, Btrfs, XFS, och tmpfs på nyare kärnor); FAT- och exFAT-enheter gör det inte, och inte heller vissa
nätverksresurser. En fil där har helt enkelt inga taggar. Arkiv och fjärrpaneler har inga heller.
