# Oznake

Dodatak za oznake omogućuje da datotekama i mapama dodijelite vlastite riječi ("posao", "računi", "za čitanje") i da
ih poslije ponovno pronađete po oznaci. Oznake su one koje koristi KDE-ov Dolphin: čuvaju se uz svaku datoteku u
njezinu proširenom atributu `user.xdg.tags`, pa se oznaka dodijeljena u Navigatoru vidi u Dolphinu i obratno, a oznake
putuju s datotekom kada se kopira ili premješta na disk iste vrste.

## Prikaz oznaka

- Označeni naziv ima `•` iza sebe u pločama.
- Okvir *Postavljanje stupaca* (`Alt+K`) ima stupac *Oznake...* za detaljni prikaz, isprva isključen, koji navodi oznake
  svake datoteke.
- `Alt+B` (redoslijed) ima *po oznakama*: prvo datoteke s oznakama, grupirane po oznakama, a na kraju one bez oznaka.

## Označavanje

Odaberite datoteke (ili postavite pokazivač na jednu) i izaberite `Alati > Dodaci > Označavanje > Označi...` ili
*Oznake...* u izborniku desnog klika ploče (pod *Dodaci*). Okvir prikazuje oznake koje sve datoteke dijele, odvojene
zarezima. Promijenite ih i pritisnite `Enter`:

- oznaka koju dodate dodaje se svakoj odabranoj datoteci;
- oznaka koju uklonite uklanja se sa svake odabrane datoteke;
- ostale oznake svake datoteke ostaju nepromijenjene.

Brisanje retka uklanja zajedničke oznake. Oznaka ne može sadržavati zarez.

Oznake se zapisuju kao i atributi datoteka (`Alt+E`), pa ih dodatak koji čuva vaše datoteke može odbiti, a *Kao root*
nudi se ondje gdje nemate dopuštenje. `Datoteka > Poništi` (`Ctrl+Z`) vraća oznake kakve su bile.

## Traženje po oznaci

`Alati > Dodaci > Označavanje > Traži po oznaci...` traži oznaku i navodi svaku datoteku i mapu ispod mape ploče koja
je ima, bez obzira na veličinu slova (`Red` pronalazi `red`). Popis je popis rezultata pretraživanja: radite s
datotekama kao u bilo kojoj ploči, a `..` vas vraća natrag.

## Gdje oznake rade

Samo na datotekama na disku ovog računala i samo ondje gdje datotečni sustav čuva proširene atribute. Uobičajeni
datotečni sustavi Linuxa to čine (ext4, Btrfs, XFS i tmpfs na novijim jezgrama); FAT i exFAT pogoni ne čine, a ne čine
ni neki mrežni dijeljeni resursi. Datoteka ondje jednostavno nema oznaka. Nemaju ih ni arhive ni udaljene ploče.
