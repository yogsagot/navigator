# Prozori

Upravitelji datoteka, preglednici, uređivači i alati otvaraju se svaki u vlastitom prozoru na radnoj površini.
Izbornik *Prozor* ih raspoređuje.

## Rad s prozorima

| Tipka | Što radi |
|---|---|
| `F9` | Prelazi na sljedeći prozor |
| `Shift+F9` | Prelazi na prethodni prozor |
| `Alt+0` | Navodi prozore |
| `Alt+Z` | Uvećava prozor na cijelu radnu površinu i vraća ga |
| `Ctrl+F5` | Pomiče prozor strelicama ili mu mijenja veličinu uz `Shift` i strelice; `Enter` ga ostavlja ondje, `Esc` ga vraća |
| `Ctrl+F4` | Zatvara prozor |

*Prozor > Popločaj* i *Kaskadno* raspoređuju sve prozore odjednom, a *Zatvori sve* ih zatvara sve. Mišem
povucite prozor za gornji rub, promijenite mu veličinu donjim desnim kutom, a klikom na prozor ga dovedite
naprijed.

Svaki prozor ima broj, prikazan u popisu prozora.

## Dva prikaza jednog teksta

*Prozor > Novi prikaz*, ili *Uređivač > Datoteka > Novi prikaz*, otvara drugi prozor na tekstu uređivača ispred.
Oba prikazuju isti tekst: ono što utipkate u jednom pojavljuje se u drugom, a dijele jednu povijest poništavanja i
jedno spremanje. Svaki ima vlastiti pokazivač, pomicanje i blok, pa možete raditi na dva mjesta dugačke datoteke
istodobno.

## Radnje u pozadini

Kopiranje, premještanje ili brisanje može se poslati u pozadinu gumbom *Pozadina* u njegovu okviru napretka.
Postotak na traci izbornika tada pokazuje dokle je stiglo, a `?` da čeka odgovor. *Prozor > Postupak u
pozadini*, ili klik na postotak, ponovno prikazuje okvir napretka; kad radi više radnji, najprije ih navodi,
najstariju prvu, s pokazivačem na onoj koja čeka odgovor.

## Spremanje radne površine

*Mogućnosti > Spremi radnu površinu* pamti otvorene prozore: svaki upravitelj datoteka s mapama, prikazima i
razvrstavanjem njegovih ploča, svaki uređivač s datotekom i mjestom, svaki preglednik s datotekom i mjestom,
svaku tablicu sa zapisom, prozor stabla, prozor Volumeni, kalkulator, kalendar i položaj svakog prozora.
*Mogućnosti > Učitaj radnu površinu* zatvara trenutno otvorene prozore i vraća zapamćene; aktivna ploča ostaje u
mapi u kojoj je sada, osim ako je na stranici [Pokretanje](settings.md#pokretanje) u postavkama označeno *Zadrži
mapu*. Kad je ondje označeno *Automatski spremi radnu površinu*, radna se površina sprema pri izlasku i vraća pri
sljedećem pokretanju; mape zadane [naredbenim retkom](command-line.md) imaju prednost pred spremljenima.

## Popis prozora

`Alt+0`, ili *Prozor > Popis*, navodi otvorene prozore, onaj ispred prvi.

![Okvir Upravitelj prozora s popisom četiriju prozora: uređivač, preglednik, kalkulator i upravitelj datoteka](shots/window-list.svg)

- *OK*, ili `Enter`, ide na prozor ispod pokazivača.
- Znamenka ide ravno na prozor s tim brojem.
- *Zatvori* zatvara prozor ispod pokazivača. Popis ostaje otvoren, pa možete zatvoriti više njih.
- *Odustani* ostavlja sve kako jest.

## Paleta naredbi

`Alt+Shift+P`, ili *Paleta naredbi* u izborniku `≡`, navodi svaku naredbu koja se odnosi na mjesto na kojem ste:
stavke izbornika, među njima i one aktivnog prozora, te naredbe koje pokreće samo tipka. Svaka je prikazana sa
svojom tipkom, a ona koja se sada ne može pokrenuti je siva.

![Paleta naredbi s upisanim 'copy' i tri naredbe koje odgovaraju](shots/command-palette.svg)

Utipkajte nekoliko slova naredbe, redom, da suzite popis. `Enter` pokreće naredbu ispod pokazivača, a `Esc`
zatvara popis.
