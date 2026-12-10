# Pokretanje Navigatora

Naredba je `nav`:

```sh
nav [LEFT] [RIGHT] [options]
```

`LEFT` i `RIGHT` su mape na kojima se otvaraju dvije ploče. S jednom se obje ploče otvaraju na njoj; bez ijedne obje
se otvaraju na trenutačnoj mapi. Svaka može biti adresa mjesta koje nije disk, poput
`sftp://user@host/dir` ili `trash:///`, ili adresa koju dodaje [dodatak](plugins.md), poput `ftp://host/`; vidi
[Mjesta osim diska](drives.md).

Mogućnost zadana u naredbenom retku vrijedi samo za tu sesiju. Pretpostavlja se [postavkama](settings.md) i nikad
se ne zapisuje natrag u njih.

## Datoteke i mjesta

| Mogućnost | Što radi |
|---|---|
| `-e FILE`, `--edit FILE` | Otvara datoteku u [uređivaču](editor.md) pri pokretanju. Navedite je više puta za više datoteka. Naziv koji još ne postoji stvara se kad spremite |
| `--config PATH` | Čita i sprema postavke u drugu datoteku, a ne u `~/.config/navigator/navigator.ini` |
| `--database PATH` | Čuva povijesti i knjižne oznake u drugoj datoteci, a ne u `~/.local/state/navigator/navigator.db` |
| `--version` | Ispisuje inačicu i koja je kopija Navigatora instalirana, te izlazi |

Datoteke koje su pokraj `navigator.ini` -- [korisnički izbornik i pridruživanja datoteka](user-menu.md), prečaci
tipkovnice, palete -- ne sele se s `--config`: ostaju u `~/.config/navigator`.

## Boje i znakovi

| Mogućnost | Što radi |
|---|---|
| `--theme NAME` | Koristi drugu shemu boja |
| `--list-themes` | Ispisuje nazive shema boja i izlazi |
| `--palette dos` | Prikazuje svaku boju onako kako ju je prikazivala DOS Navigatorova VGA kartica, bez obzira na vlastitu shemu boja terminala |
| `--palette terminal` | Prepušta šesnaest boja vlastitoj shemi boja terminala |
| `--reprogram-palette` | Postavlja šesnaest boja terminala na DOS-ove dok Navigator radi, za terminal kojem se boje ne mogu zadati drukčije |
| `--colors DEPTH` | Koliko boja terminal prikazuje: `mono`, `8`, `16`, `256` ili `truecolor`. `auto` se ravna prema `$COLORTERM` i `$TERM` |
| `--glyphs SET` | Koje znakove crta font terminala: `ascii` crta okvire znakovima `+` i `-`, `unicode` crta kutije, `nerd` dodaje ikonu pokraj svakog naziva datoteke za Nerd Font. `auto` pogađa |
| `--marks LOOK` | Kako izgledaju potvrdni okviri i izborni gumbi: `dos` je `[X]` i `(•)`, `brackets` je `[✓]` i `(●)`, `boxes` nema zagrada |
| `--charset NAME` | Skup znakova terminala koji nije UTF-8, poput `koi8-r`, `cp866` ili `iso8859-2`. Bez njega se koristi onaj iz lokalizacije |
| `--graphics HOW` | Kako preglednik crta sliku: `kitty`, `sixel` ili `none` za prikaz njezinih bajtova. Bez njega se terminal pita |
| `--no-dim-modal` | Ostavlja ono što je iza dijaloškog okvira u punoj boji, umjesto prigušeno; `--dim-modal` to ponovno uključuje |

[Tipke i boje](customizing.md#boje) govore više o temama.

## Jezik i smjer

| Mogućnost | Što radi |
|---|---|
| `--language CODE` | Jezik naslova i poruka, poput `lv`, `ru`, `ja` ili `en`. Bez nje se koristi *Jezik* iz postavki, a inače `$LANG` |
| `--direction auto` | Zrcali zaslon kad se jezik piše zdesna nalijevo, poput hebrejskog ili arapskog. Bez mogućnosti koristi se *Smjer teksta* iz postavki, koji počinje kao ovo |
| `--direction rtl` | Zrcali zaslon bez obzira na jezik, tako da se čita zdesna nalijevo |
| `--direction ltr` | Nikad ne zrcali zaslon |
| `--bidi app` | Navigator sam slaže tekst zdesna nalijevo prije slanja. Bez mogućnosti terminal se prepoznaje i bira se pravi način |
| `--bidi words` | Svaka se riječ zdesna nalijevo šalje obrnuta, za terminal poput kittyja koji je ponovno okreće |

Isti su izbori na stranici [Sučelje](settings.md#sučelje) postavki.

## Kad nešto pođe po zlu

| Mogućnost | Što radi |
|---|---|
| `--on-error dialog` | Neočekivana pogreška prikazuje okvir s pojedinostima i možete nastaviti |
| `--on-error crash` | Neočekivana pogreška prekida Navigator i ispisuje pojedinosti |

U oba se slučaja pogreška dodaje u `errors.log`, pokraj baze podataka: u `~/.local/state/navigator` ili u mapi koju
navodi `--database`. Stranica [Sustav](settings.md#sustav) postavki ima isti izbor.

## Unutar Navigatora

Upisivanje `nav` u Navigatorov vlastiti naredbeni redak ne pokreće drugu kopiju: javlja da Navigator već radi i da
se `Ctrl+O` vraća u njega.
