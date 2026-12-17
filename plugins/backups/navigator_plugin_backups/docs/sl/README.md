# Varnostne kopije

Vtičnik backups odpre skladišča [restic](https://restic.net) in [BorgBackup](https://www.borgbackup.org) na plošči.
Posnetki skladišča so prikazani kot mape, v vsaki pa je to, kar je shranil. `F3` prikaže datoteko, kakršna je bila
takrat, `F5` pa kopira datoteke in mape na drugo ploščo: obnovite lahko samo tisto, kar potrebujete, brez obnove
celotnega posnetka. Ničesar v skladišču ni mogoče spremeniti od tu.

Vtičnik sam zažene `restic` ali `borg`, zato mora biti tisti, ki ga uporabljate, nameščen. Če ukaz manjka, je njegov
ukaz v meniju siv in pove, kaj namestiti.

## Odpiranje skladišča

- `Orodja > Povezava > Skladišče restic...` ali `Skladišče borg...` ali isti ukazi pod *Povezava* v seznamu
  `Alt+F1`/`Alt+F2`. Skladišče vnesite tako, kot bi ga podali samemu orodju: mapo, na primer `/srv/backup`, ali
  oddaljeno skladišče, na primer `sftp:ann@nas:/srv/restic`, `s3:s3.amazonaws.com/bucket` ali `ssh://ann@nas/./borg`.
- Na mapi skladišča na plošči ukaz kontekstnega menija *Vtičniki > Odpri kot skladišče varnostnih kopij*.

`Alt+H` (*Prekini povezavo*) ga zapre, kot zapre vsako povezavo.

## Kaj je prikazano

| Kje | Kaj |
|---|---|
| Koren | restic: vsak posnetek, poimenovan po času, ko je bil narejen, in po kratkem id-ju (`2026-12-08_101500_ab12cd34`). borg: vsak arhiv pod svojim imenom |
| V posnetku | Datoteke in mape, ki jih je shranil, z velikostmi, časi in dovoljenji; povezave kažejo, kam so kazale |

restic izpiše po eno mapo naenkrat, zato se tudi ogromen posnetek odpre hitro. borg zna izpisati arhiv le v celoti,
zato prvi vstop v arhiv borg prebere vsa imena njegovih datotek (enkrat: seznam se ohrani). Velik arhiv lahko traja
nekaj časa.

`F3` najprej pridobi celotno datoteko, ker nobeno od orodij ne zna prebrati dela datoteke.

## Gesla

Ko je skladišče šifrirano, Navigator vpraša za njegovo geslo (borg mu pravi šifrirna fraza), *Shrani v zbirko ključev*
pa ga shrani v zbirko ključev namizja. Do orodja pride prek njegovega okolja (`RESTIC_PASSWORD`, `BORG_PASSPHRASE`),
nikoli prek ukazne vrstice, ki bi jo lahko videli drugi programi.

Če vaše okolje orodju geslo že poda (`RESTIC_PASSWORD_FILE`, `RESTIC_PASSWORD_COMMAND`, `BORG_PASSCOMMAND` in
podobno), ni nobenega vprašanja.

Vtičnik bere skladišča restic, ne da bi jih zaklenil (`--no-lock`), zato lahko brska po njih tudi med izdelavo
varnostne kopije. Za borg se uporablja ukazna vrstica različice 1.x.
