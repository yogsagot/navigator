# Versioonihaldus

Versioonihalduse plugin märgib paneelidel Mercuriali, Subversioni ja Jujutsu töökoopiate faile, nii nagu giti plugin
märgib neid giti jaoks. Töökoopia kataloogis saab iga muutunud kirje oma nime järele tähe `Valikud > Värvid` kirjete
*VCS* värvides:

| Täht | Tähendus |
|---|---|
| `M` | Muudetud |
| `A` | Lisatud |
| `D` | Kustutatud või kettalt puudu |
| `R` | Ümber nimetatud või asendatud |
| `U` | Konfliktis |
| `?` | Jälgimata (Mercurial ja Subversion; Jujutsu jälgib iga faili) |
| `!` | Eiratud, kui seda seadetes palutakse |

Kataloog saab tugevaima tähe sellest, mis tema all on muutunud, nii et muudatust saab ülevalt alla järgida.

Tähed loetakse, käivitades taustal `hg status`, `svn status` või `jj diff --summary`, kui paneel oma kataloogi loeb:
paneel ei oota neid ja need ilmuvad hetk hiljem. Neid loetakse uuesti alati, kui paneeli loetakse (`Ctrl+R`, pärast
kopeerimist, kui fail salvestatakse). Töökoopiasse ei kirjutata midagi ja serverilt ei küsita midagi: Subversioni olek on
ainult töökoopia enda oma. Jujutsu salvestab esmalt töökoopia muudatused, nagu teeb iga `jj` käsk.

Iga liigi käsk peab olema paigaldatud (`hg`, `svn`, `jj`); ilma selleta ei näita selle liigi töökoopiad lihtsalt ühtegi
tähte.

## Jujutsu ja git koos

Jujutsu hoidla, mis on loodud käsuga `jj git init --colocate`, on ühtlasi giti hoidla, ja seal näidatakse giti plugina
tähti. Plugin jätab sellise hoidla gitile, kui just *colocated_jj* pole sisse lülitatud: siis näidatakse ka Jujutsu
tähte, giti omast vasakul.

## Seaded

Failis `navigator.ini`, jaotises `[plugin_vcs]`:

| Seade | Mida see teeb |
|---|---|
| `mercurial`, `subversion`, `jujutsu` | Iga liik sees või väljas (alguses kõik sees) |
| `colocated_jj` | Jujutsu tähed hoidlas, mis on ka giti oma (alguses väljas) |
| `show_ignored` | Eiratud failide märkimine tähega `!` (alguses väljas: suurtes töökoopiates on see aeglasem) |
