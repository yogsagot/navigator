# Versionshantering

Insticksprogrammet för versionshantering märker filer i panelerna för arbetskopior i Mercurial, Subversion och Jujutsu,
på samma sätt som insticksprogrammet git märker dem för git. I en katalog i en arbetskopia får varje ändrad post en
bokstav efter sitt namn, i färgerna från posterna *VCS* i `Alternativ > Färger`:

| Bokstav | Betydelse |
|---|---|
| `M` | Ändrad |
| `A` | Tillagd |
| `D` | Raderad, eller saknas på disken |
| `R` | Omdöpt, eller ersatt |
| `U` | I konflikt |
| `?` | Ospårad (Mercurial och Subversion; Jujutsu spårar varje fil) |
| `!` | Ignorerad, när det begärs i inställningarna |

En katalog får den starkaste bokstaven av det som ändrats under den, så att du kan följa en ändring nedåt från toppen.

Bokstäverna läses genom att `hg status`, `svn status` eller `jj diff --summary` körs i bakgrunden när panelen läser sin
katalog: panelen väntar inte på dem, och de dyker upp ett ögonblick senare. De läses igen varje gång panelen läses
(`Ctrl+R`, efter en kopiering, när en fil sparas). Ingenting skrivs till arbetskopian, och ingenting begärs av en
server: Subversions status är arbetskopians egen. Jujutsu registrerar först arbetskopians ändringar, som varje
`jj`-kommando gör.

Kommandot för varje sort måste vara installerat (`hg`, `svn`, `jj`); utan det visar den sortens arbetskopior helt
enkelt inga bokstäver.

## Jujutsu och git tillsammans

Ett Jujutsu-förråd som skapats med `jj git init --colocate` är också ett git-förråd, och insticksprogrammet gits
bokstäver visas där. Insticksprogrammet lämnar ett sådant förråd åt git om inte *colocated_jj* är satt; då visas även
Jujutsus bokstav, till vänster om gits.

## Inställningar

I `navigator.ini`, under `[plugin_vcs]`:

| Inställning | Vad den gör |
|---|---|
| `mercurial`, `subversion`, `jujutsu` | Varje sort på eller av (alla på från början) |
| `colocated_jj` | Jujutsus bokstäver i ett förråd som också är gits (av från början) |
| `show_ignored` | Märk ignorerade filer med `!` (av från början: det är långsammare i stora arbetskopior) |
