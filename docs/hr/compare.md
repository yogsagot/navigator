# Usporedba

## Usporedi mape

*Ploča > Usporedi mape* uspoređuje datoteke dviju ploča po nazivu.

![Okvir Usporedi mape: što usporediti i što učiniti s datotekama koje se razlikuju](shots/compare-directories.svg)

- *Usporedi veličinu*, *Usporedi vrijeme*, *Usporedi atribute* i *Usporedi sadržaj* biraju po čemu se dvije
  datoteke istog naziva smatraju istima. Samo *Usporedi sadržaj* čita datoteke i traje dulje.
- *Odaberi* označava, u svakoj ploči, datoteke koje nemaju parnjaka u drugoj. Kopiranjem označenih datoteka
  preko, druga se mapa dovodi na isto stanje.
- *Poništi odabir* umjesto toga uklanja oznake s tih datoteka.
- *Prozor, rekurzivno* uspoređuje mape sa svime unutar njih i otvara prozor Uskladi.

## Uskladi

Prozor Uskladi navodi svaku datoteku koja postoji samo na jednoj strani ili se razlikuje, a mapa lijeve ploče je
lijevo. Svaki redak ima radnju: kopiraj udesno, kopiraj ulijevo, izbriši ili preskoči. Prozor predlaže jednu, a
izbornik *Uskladi* mijenja je za redak pod pokazivačem ili za sve retke odjednom.

![Prozor Uskladi: tri datoteke koje se razlikuju, svaka sa smjerom u kojem bi se kopirala te veličinama i datumima na objema stranama](shots/synchronize.svg)

- *Uskladi*, `F5`, izvršava radnje, uz prethodno pitanje.
- *Usporedi datoteke*, `Enter` ili `F3`, prikazuje dvije datoteke retka jednu pokraj druge.
- *Usporedi ponovno*, `Ctrl+R`, ponovno čita obje mape.
- *Prikaži samo lijevo*, *Prikaži samo desno*, *Prikaži različito* i *Prikaži istovjetno* biraju koji su retci
  navedeni.
- *Stablo*, `Ctrl+T`, ispisuje retke kao stablo mapa.
- *Mogućnosti* određuju kako se datoteke uspoređuju i [masku datoteka](panels.md#maske-datoteka) koja kaže koje se
  datoteke razmatraju.

### Mogućnosti

*Mogućnosti* u prozoru Uskladi određuju što se uspoređuje i kako. *OK* ponovno uspoređuje obje mape.

- *Maska* bira datoteke koje se razmatraju; prazna uspoređuje sve. Uzorci se odvajaju znakom `;`. Znak `-` ispred
  uzorka izostavlja njegove datoteke, a `/` iza njega imenuje mape: `*.py;-.git/`.
- *Vremena su ista* kaže koliko blizu moraju biti dva vremena: *Točno, na sekundu*, *Unutar 2 sekunde (FAT)* ili
  *Unutar minute (FTP)*.
- *Ili točno sat razlike* također vremena razmaknuta za jedan sat smatra istima, što promjena ljetnog računanja
  vremena čini FAT disku.
- *Asimetrično: desno postaje kopija lijevog* predlaže brisanje onoga što ima samo desna strana i kopiranje svake
  datoteke koja se razlikuje udesno, bez obzira na to koja je novija.

## Usporedi datoteke

*Datoteka > Usporedi datoteke* prikazuje dvije datoteke jednu pokraj druge s označenim razlikama. Uzima dvije
označene datoteke aktivne ploče. Ako nijedna nije označena, uzima datoteku pod pokazivačem i datoteku istog
naziva u drugoj ploči ili, kada takve nema, datoteku pod pokazivačem druge ploče.

![Dvije verzije datoteke jedna pokraj druge, s označenim promijenjenim i dodanim recima](shots/compare-files.svg)
