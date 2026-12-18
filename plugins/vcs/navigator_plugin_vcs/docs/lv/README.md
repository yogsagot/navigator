# Versiju kontrole

Versiju kontroles spraudnis paneļos atzīmē Mercurial, Subversion un Jujutsu darba kopiju failus tāpat, kā git
spraudnis tos atzīmē git. Darba kopijas direktorijā katram mainītajam ierakstam aiz nosaukuma ir burts
`Iestatījumi > Krāsas` *VCS* ierakstu krāsās:

| Burts | Nozīme |
|---|---|
| `M` | Mainīts |
| `A` | Pievienots |
| `D` | Dzēsts vai diskā trūkst |
| `R` | Pārdēvēts vai aizstāts |
| `U` | Konfliktā |
| `?` | Neizsekots (Mercurial un Subversion; Jujutsu izseko katru failu) |
| `!` | Ignorēts, ja tas prasīts iestatījumos |

Direktorija saņem stiprāko burtu no tā, kas zem tās mainīts, tāpēc izmaiņai var sekot lejup no augšas.

Burti tiek nolasīti, fonā palaižot `hg status`, `svn status` vai `jj diff --summary`, kad panelis nolasa savu
direktoriju: panelis tos negaida, un tie parādās mirkli vēlāk. Tos nolasa no jauna ikreiz, kad no jauna tiek nolasīts
panelis (`Ctrl+R`, pēc kopēšanas, kad tiek saglabāts fails). Darba kopijā nekas netiek rakstīts, un serverim nekas
netiek prasīts: Subversion statuss ir tikai darba kopijas. Jujutsu vispirms ieraksta darba kopijas izmaiņas, kā to
dara katra `jj` komanda.

Katra veida komandai jābūt instalētai (`hg`, `svn`, `jj`); bez tās šā veida darba kopijas vienkārši nerāda burtus.

## Jujutsu un git kopā

Jujutsu repozitorijs, kas izveidots ar `jj git init --colocate`, ir arī git repozitorijs, un tajā redzami git
spraudņa burti. Spraudnis šādu repozitoriju atstāj git, ja vien nav iestatīts *colocated_jj*; tad tiek rādīts arī
Jujutsu burts, pa kreisi no git burta.

## Uzstādījumi

Failā `navigator.ini`, sadaļā `[plugin_vcs]`:

| Uzstādījums | Ko tas dara |
|---|---|
| `mercurial`, `subversion`, `jujutsu` | Katrs veids ieslēgts vai izslēgts (sākumā visi ieslēgti) |
| `colocated_jj` | Jujutsu burti repozitorijā, kas ir arī git repozitorijs (sākumā izslēgts) |
| `show_ignored` | Atzīmēt ignorētos failus ar `!` (sākumā izslēgts: lielās darba kopijās tas ir lēnāk) |
