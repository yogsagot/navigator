# Posnetki

Vtičnik za posnetke prikazuje starejše različice mape ali datoteke iz posnetkov, ki jih vaš datotečni sistem že hrani:

| Vrsta | Od kod prihajajo |
|---|---|
| snapper | Posnetki Btrfs, ki jih naredi snapper (openSUSE, Fedora in drugi), z njihovimi datumi in opisi |
| Timeshift | Posnetki Timeshift, v načinu Btrfs in v načinu rsync (tudi na drugem disku) |
| ZFS | Posnetki nabora podatkov ZFS |
| `.snapshot` | Posnetki, ki jih NetApp ali drug datotečni strežnik ponuja prek NFS ali SMB |

Nič se ne spremeni: posnetki se samo berejo, vrnitev nečesa pa je navadno kopiranje.

## Prejšnje različice

`Disk > Vtičniki > Prejšnje različice...` navede posnetke, ki vsebujejo mapo aktivne plošče, od najnovejšega naprej, z datumom, vrsto, imenom in opisom. Pri posnetku, narejenem preden je mapa obstajala, piše *(takrat ni obstajal)*. Izberite enega: aktivna plošča gre v mapo, kakršna je bila v tem posnetku, druga plošča pa v mapo, kakršna je zdaj. Datoteko obnovite tako, da jo s `F5` kopirate čez.

Ko je plošča že v posnetku, se seznam začne s *Trenutna različica*, ki jo vrne v mapo, kakršna je zdaj.

## Primerjaj s posnetkom

`Disk > Vtičniki > Primerjaj s posnetkom...` na enak način vpraša za posnetek, postavi plošči drugo ob drugo in odpre okno *Uskladi*: vsako datoteko, ki se razlikuje med posnetkom in zdajšnjim stanjem, navzdol po obeh drevesih. Njegov `F5` kopira izbrano stran čez, kot pri `Primerjaj mape`.

## Različice datoteke

*Različice te datoteke* v kontekstnem meniju datoteke (pod *Vtičniki*) navede kopijo te datoteke v vsakem posnetku, ki jo ima, od najnovejše naprej. Njihove velikosti in datumi pokažejo, katere se razlikujejo. `F3` eno prikaže, `F5` jo kopira nazaj, `..` pa se vrne v mapo.

## Ko ni najdeno nič

- Mapa je v datotečnem sistemu brez posnetkov (ext4, XFS brez posnetkov LVM): ni česa prikazati.
- Posnetki pripadajo uporabniku root. V openSUSE lahko `/.snapshots` bere samo root in vtičnik to pove, namesto da ne bi našel ničesar. Da jih vidite, zaženite Navigator kot root ali svojemu uporabniku dovolite branje posnetkov.
- Posnetki ZFS so navedeni po imenu, ne da bi se pogledalo vanje, zato se posnetek, narejen preden je mapa obstajala, izkaže šele, ko ga odprete.
