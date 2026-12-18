# Muzika

Shtojca music lexon etiketat e këngëve tuaja (MP3, FLAC, Ogg, Opus, M4A dhe të tjera), i shfaq në panele, riemërton
këngët sipas tyre dhe i redakton.

## Në panele

Kutia *Cilësimi i kolonave* (`Alt+K`) ka, për pamjen e detajuar, *Artisti*, *Albumi*, *Titulli*, *Pjesa* (`3/12`) dhe
*Kohëzgjatja* (`3:45`), të gjitha të fikura në fillim. `Alt+B` (renditja) ka *sipas albumit dhe pistës*: sipas artistit
të albumit, albumit, diskut dhe pistës, ashtu siç luhet albumi.

Këngët lexohen vetëm kur shfaqet njëra nga këto kolona, ose kur paneli renditet sipas albumit, kështu që një dosje ku
nuk i përdorni nuk kushton asgjë.

## Riemërto sipas etiketave

Zgjidhni këngët dhe zgjidhni `Mjetet > Shtojcat > Etiketat e muzikës > Riemërto sipas etiketave...` (edhe te
`Skedari > Mjete riemërtimi`). Hapet kutia e riemërtimit të shumëfishtë (`Alt+A`) me etiketat e çdo kënge si fusha të
maskës së emrit, duke filluar me `[F:track] - [F:title]`: `track01.mp3` bëhet `01 - Hells Bells.mp3`. Ndryshojeni
maskën si të doni:

| Fusha | Çfarë vendos |
|---|---|
| `[F:artist]`, `[F:albumartist]` | Artistin, artistin e albumit |
| `[F:album]`, `[F:title]`, `[F:genre]` | Albumin, titullin e këngës, zhanrin e saj |
| `[F:track]`, `[F:disc]` | Numrin e pistës, me dy shifra (`03`); numrin e diskut |
| `[F:year]` | Vitin |

Një `/` në një etiketë (`AC/DC`) bëhet `_`, dhe një këngë pa etiketë e lë atë fushë bosh. Gjithçka që bën kutia është
aty: pamja paraprake e çdo emri të ri, kontrollet dhe `Ctrl+Z`.

## Redakto etiketat

`Mjetet > Shtojcat > Etiketat e muzikës > Redakto etiketat...`, ose *Muzika: redakto etiketat...* në menynë e klikimit
të djathtë të një kënge (nën *Shtojcat*), shfaq titullin, artistin, albumin, artistin e albumit, vitin, pistën, diskun
dhe zhanrin. Kur janë zgjedhur disa këngë, një fushë tregon atë që kanë të gjitha, dhe është bosh aty ku ndryshojnë:
shkruhen vetëm fushat që ndryshoni, në çdo këngë të zgjedhur. Zbrazja e një fushe që e kishin të gjitha e heq atë
etiketë.

Këngët shkruhen në një fill më vete, me një kuti përparimi kur janë shumë. `Skedari > Zhbëj` (`Ctrl+Z`) i kthen
etiketat e vjetra.

Shtojca ka nevojë për paketën Python `mutagen`; pa të komandat janë gri dhe e thonë këtë.
