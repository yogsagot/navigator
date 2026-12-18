# Versiebeheer

De versiebeheer-plugin markeert bestanden in de panelen voor werkkopieën van Mercurial, Subversion en Jujutsu, zoals
de git-plugin ze markeert voor git. In een map van een werkkopie krijgt elk gewijzigd item een letter achter zijn naam,
in de kleuren van de *VCS*-items van `Opties > Kleuren`:

| Letter | Betekenis |
|---|---|
| `M` | Gewijzigd |
| `A` | Toegevoegd |
| `D` | Verwijderd, of ontbreekt op de schijf |
| `R` | Hernoemd, of vervangen |
| `U` | In conflict |
| `?` | Niet gevolgd (Mercurial en Subversion; Jujutsu volgt elk bestand) |
| `!` | Genegeerd, als daarom in de instellingen gevraagd wordt |

Een map krijgt de sterkste letter van wat eronder gewijzigd is, zodat u een wijziging van boven af naar beneden kunt
volgen.

De letters worden gelezen door `hg status`, `svn status` of `jj diff --summary` op de achtergrond uit te voeren wanneer
het paneel zijn map leest: het paneel wacht er niet op, en ze verschijnen een moment later. Ze worden opnieuw gelezen
telkens als het paneel dat wordt (`Ctrl+R`, na een kopie, wanneer een bestand wordt opgeslagen). Er wordt niets naar de
werkkopie geschreven en niets aan een server gevraagd: de status van Subversion is die van de werkkopie alleen. Jujutsu
legt eerst de wijzigingen in de werkkopie vast, zoals elke `jj`-opdracht doet.

De opdracht voor elke soort moet geïnstalleerd zijn (`hg`, `svn`, `jj`); zonder die opdracht tonen werkkopieën van die
soort gewoon geen letters.

## Jujutsu en git samen

Een Jujutsu-repository gemaakt met `jj git init --colocate` is ook een git-repository, en daar verschijnen de letters
van de git-plugin. De plugin laat zo'n repository aan git over, tenzij *colocated_jj* is ingesteld; dan wordt ook de
letter van Jujutsu getoond, links van die van git.

## Instellingen

In `navigator.ini`, onder `[plugin_vcs]`:

| Instelling | Wat het doet |
|---|---|
| `mercurial`, `subversion`, `jujutsu` | Elke soort aan of uit (aanvankelijk alle aan) |
| `colocated_jj` | De letters van Jujutsu in een repository dat ook van git is (aanvankelijk uit) |
| `show_ignored` | Genegeerde bestanden markeren met `!` (aanvankelijk uit: het is trager in grote werkkopieën) |
