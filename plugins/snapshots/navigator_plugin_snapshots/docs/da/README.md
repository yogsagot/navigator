# Snapshots

Snapshots-pluginet viser tidligere versioner af en mappe eller en fil ud fra de snapshots, dit filsystem allerede
gemmer:

| Slags | Hvor de kommer fra |
|---|---|
| snapper | Btrfs-snapshots lavet af snapper (openSUSE, Fedora og andre), med deres datoer og beskrivelser |
| Timeshift | Timeshifts snapshots, i Btrfs-tilstand og i rsync-tilstand (også på en anden disk) |
| ZFS | Et ZFS-datasæts snapshots |
| `.snapshot` | De snapshots, som en NetApp eller en anden filserver stiller til rådighed over NFS eller SMB |

Intet ændres: snapshottene læses kun, og at få noget tilbage er en almindelig kopiering.

## Tidligere versioner

`Disk > Plugins > Tidligere versioner...` viser de snapshots, der indeholder det aktive panels mappe, nyeste først,
med dato, slags, navn og beskrivelse. Ved et snapshot, der blev taget, før mappen fandtes, står der
*(fandtes ikke dengang)*. Vælg et: det aktive panel går til mappen, som den var i det snapshot, og det andet panel til
mappen, som den er nu. For at gendanne en fil kopierer du den over med `F5`.

Når panelet allerede er inde i et snapshot, begynder listen med *Nuværende version*, som fører det tilbage til mappen,
som den er nu.

## Sammenlign med snapshot

`Disk > Plugins > Sammenlign med snapshot...` spørger efter et snapshot på samme måde, stiller panelerne side om side
og åbner vinduet *Synkronisér*: hver fil, der er forskellig mellem snapshottet og nu, ned gennem begge træer. Dets `F5`
kopierer den valgte side over, som i `Sammenlign mapper`.

## Versioner af en fil

*Versioner af denne fil* i en fils højrekliksmenu (under *Plugins*) viser filens kopi i hvert snapshot, der har en,
nyeste først. Deres størrelser og datoer viser, hvilke der er forskellige. `F3` viser en, `F5` kopierer den tilbage, og
`..` vender tilbage til mappen.

## Når intet findes

- Mappen ligger på et filsystem uden snapshots (ext4, XFS uden LVM-snapshots): der er intet at vise.
- Snapshottene tilhører root. På openSUSE kan `/.snapshots` kun læses af root, og pluginet siger det i stedet for at
  finde ingenting. Kør Navigator som root, eller giv din bruger lov til at læse snapshottene, for at se dem.
- ZFS-snapshots listes efter navn uden at blive kigget ind i, så et snapshot, der blev taget, før mappen fandtes,
  opdages først, når du åbner det.
