# Naredbeni redak i konzola

Ispod ploča je naredbeni redak, a iza prozora konzola: terminal u kojem radi vaša ljuska.

## Naredbeni redak

Što god upišete dok ploča ima tipkovnicu, ide u naredbeni redak. `Enter` ga izvodi u ljusci, u mapi aktivne ploče, a
izlaz se pojavljuje u konzoli.

![Naredbeni redak s upisanim 'cat s' i popisom dvaju naziva koji ga dovršavaju](shots/completion.svg)

| Tipka | Što radi |
|---|---|
| `Enter` | Izvodi naredbu |
| `Ctrl+Enter` | Stavlja u redak naziv datoteke pod pokazivačem |
| `Ctrl+E`, `Ctrl+X` | Prizivaju prethodnu i sljedeću naredbu |
| `Tab` | Dovršava riječ koja se upisuje, kad redak ima tekst |
| `Esc` | Briše redak |

Dok redak ima tekst, `Left`, `Right`, `Home` i `End` ga uređuju. `Enter` na programu u ploči pokreće ga.

Nakon naredbe ploče ponovno čitaju svoje mape, a aktivna ploča slijedi ljusku ako je naredba promijenila mapu.

## Konzola

`Ctrl+O` skriva prozore i prikazuje konzolu; ponovni `Ctrl+O` vraća ih. Dok su prozori skriveni, tipke idu ljusci
ili programu koji u njoj radi.

![Konzola: dvije naredbe upisane uz prompt ljuske, ls -l i git status --short, s njihovim izlazom, te naredbeni redak na dnu](shots/console.svg)

`Shift+PgUp` i `Shift+PgDn` listaju unatrag po onome što je konzola prikazala, a `Shift+Up` i `Shift+Down` listaju
po jedan redak.

Dok program radi u konzoli, dobiva sve tipke, uključujući `F1` i `F10`; najprije ga napustite na njegov način.

## Naredba u prozoru

Naredba može raditi u vlastitom prozoru, pokraj ploča, umjesto na konzoli. Počnite naredbeni redak znakom `&` ili
pritisnite `Shift+Enter` umjesto `Enter`.

![Udaljena ljuska u prozoru naslovljenom ssh backup@files.example.org: pozdrav poslužitelja i naredba df s izlazom](shots/command-window.svg)

Program u prozoru dobiva sve tipke osim onih koje dovode neki drugi prozor naprijed. Kad završi, prozor zadržava
svoj izlaz, a njegov naslov kaže kako je završio; `Esc` ili `Enter` ga zatvara. Zatvaranje prozora dok program radi
prekida program.

*Alati > Udaljena ljuska* u takvom prozoru otvara ljusku na poslužitelju, u spremniku ili na uređaju.

## Izvrši naredbu

*Datoteka > Izvrši naredbu OS-a* traži naredbu u retku koji dijeli povijest s naredbenim retkom.

- *U prozoru* izvodi je u vlastitom prozoru, a ne na konzoli.
- *Uvećano* otvara taj prozor preko cijele radne površine.
- *Modalno* drži tipkovnicu u tom prozoru dok se ne zatvori.

## Povijest naredbi

`Alt+F8`, ili *Alati > Povijest naredbi*, navodi naredbe koje ste upisali, najnovija zadnja.

![Okvir Povijest naredbi: šest naredbi, prva označena kao zadržana, te gumbi Pokreni, Umetni, Uredi, Ukloni i Odustani](shots/command-history.svg)

- *Pokreni*, ili `Enter`, izvodi naredbu pod pokazivačem.
- *Umetni* je stavlja u naredbeni redak bez izvođenja.
- *Uredi* je mijenja u okviru; promijenjena naredba postaje najnovija.
- *Ukloni*, ili `Del`, uklanja je iz povijesti.

Tipkanje na popisu ide u redak *Filter* iznad njega, a popis prikazuje samo naredbe koje sadrže taj tekst, bez obzira
na veličinu slova; `Esc` ga briše, a briše ga i *X* pokraj njega.

*Alati > Neizrazito traženje povijesti*, `Alt+Shift+F8`, pretražuje naredbe upisane ovdje i u ljusci pomoću `fzf`.

## Povijesti datoteka

`Alt+PgDn` navodi prethodno pregledane datoteke, a `Alt+PgUp` prethodno uređivane datoteke; to su *Povijest pregleda
datoteka* i *Povijest uređivanja datoteka* u izborniku *Alati*. *Otvori* ponovno otvara datoteku pod pokazivačem, a
*Izbriši zapis* je uklanja s popisa.
