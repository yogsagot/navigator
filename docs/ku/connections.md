# Girêdan

Panel çawa li ser pêşkêşkarekê tê danîn, û girêdanên ku tu bikar tînî çawa têne hiştin. Her cureyê cihan çi ye, û
awayên din ên gihîştina wan, di [Cihên din ji dîskê](drives.md) de ne.

## Rêvebirê girêdanan

Her tomarek Amûr > *Girêdan*, wekî *SSH (SFTP)* (`Alt+F11`), girêdanên ji bo wê protokolê hatine hiştin li çepê û rêzên
girêdanekê li rastê vedike.

![Qutiya girêdana SSH: sê girêdanên tomarkirî li çepê, nav, mêvandar, bikarhêner, port û peldanka ya yekem li rastê](shots/link-manager.svg)

- Qutî bi rêzên vala vedibe. Wan tije bike û ji bo girêdaneke ku nayê hiştin *Girêde* bitikîne.
- Girêdanekê di bin *Tomarkirî* de hilbijêre ku di rêzan de were danîn. Du tikandin girêdide.
- *Nû* girêdaneke hiştî çêdike, di bin navekî ku tu dikarî li ser binivîsî. *Tomar bike* ya te guhertî dihêle;
  girêdana guhertî bi `*` tê nîşankirin, û derketin ji wê dipirse ka were tomarkirin. *Jê bibe* girêdanê radike.
- *Girêde* panela çalak diçîne wir. Ji Amûr > *Şêla dûr* li şûna wê şêlekê di paceyekê de vedike.

Rêz yên [girêdanekê](#girêdanek) ne. Her yek tiştê ku beriya wê di wê de bû tê bîra xwe; `Down` li ser rêzekê
dîroka wê vedike.

Rêvebirê SSH sê tiştên din heye:

- *Vebijarkên ssh* dema şêleke dûr tê vekirin bo `ssh` têne dayîn.
- *Şandin* [şandinên portê](#şandinên-portê) yên girêdanê diyar dike.
- *Kilîtê kopî bike* yek ji kilîtên te yên giştî datîne ser pêşkêşkar, da ku girêdanên paşê şîfreyê nexwazin.

*Rêk bixe* a rêvebirê rclone `rclone config` dixebitîne da ku dûran saz bike.

## Girêdanek

![Qutiya girêdana SSH tije: mêvandar, bikarhêner, port, peldank û nav, û Di lîsteya girêdanan de bihêle](shots/connect.svg)

| Rêz | Ew çi ye |
|---|---|
| *Pêşkêşkar* | Navê an navnîşana pêşkêşkarê. Ji bo SSH, navê `Host` ji `~/.ssh/config` dixebite, û tiştê pel dibêje bikarhêner û portek ku vala hatine hiştin tije dike |
| *Bikarhêner* | Bikarhênerê ku pê tê girêdan |
| *Port* | Port, dema ne ya asayî ya protokolê be |
| *Peldank* | Cihê ku panel li ser pêşkêşkar lê dest pê dike |
| *Nav* | Navê ku girêdan di bin de tê hiştin |

Rêz di navbera protokolan de piçekî cuda ne: girêdana FTP *Bi TLS şîfre bike* heye, ya ku wê dike FTPS, û cihê
GVfs/KIO tenê *Nav* û *URI* heye.

*Di lîsteya girêdanan de bihêle* girêdanê bi navê wê tomar dike, da ku bi yek gavê dîsa were girêdan.

## Şîfre û rista şîfreyê

Şîfreya pêşkêşkarekê, an rista şîfreyê ya kilîteke taybet, dema girêdan hewce dike tê pirsîn. *Di kilîtdankê de
tomar bike* wê di kilîtdanka sermaseyê de dihêle, da ku careke din neyê pirsîn. Ew tenê li cihê ku kilîtdank
heye tê nîşandan.

## Kilîta mêvandarê nenas

Cara yekem ku tu bi pêşkêşkarekî SSH ve girêdidî, kilîta wî ya mêvandarê di `~/.ssh/known_hosts` de tune ye, û tê
pirsîn ka were berdewamkirin, wekî ku `ssh` dipirse.

![Pirsa Unknown SSH host: mêvandar, cureyê kilîta wî û şopa tiliyê, û bişkojkên Pejirîne, Tomar bike û Betal](shots/host-key.svg)

- *Pejirîne* kilîtê tenê ji bo vê girêdanê bawer dike.
- *Tomar bike* wê her wiha li `~/.ssh/known_hosts` dinivîse, da ku careke din neyê pirsîn.
- *Betal* nagirêde.

Berî ku bipejirînî, şopa tiliyê ya nîşandayî bi ya ku te ji rêveberê pêşkêşkarê girtiye bidin ber hev.

## Şandinên portê

*Şandin* di rêvebirê SSH de şandinên portê yên girêdanekê lîste dike. *Zêde bike*, *Guhertin* û *Jê bibe* lîsteyê
diguherînin, ya ku dema tu tomar dikî bi girêdanê re tê hiştin.

![Qutiya Port forwards: du şandinên heremî, yek dûr û yek dinamîk a SOCKS, bi Zêde bike, Guhertin û Jê bibe](shots/port-forwards.svg)

| Cure | Çi dike |
|---|---|
| *Heremî (-L)* | Portek li ser vê makîneyê digihîne armancê, ku ji pêşkêşkar tê gihîştin |
| *Dûr (-R)* | Portek li ser pêşkêşkar digihîne armancê, ku ji vê makîneyê tê gihîştin |
| *Dinamîk, SOCKS (-D)* | Portek li ser vê makîneyê bi riya pêşkêşkar proxyyeke SOCKS e |

*Navnîşana guhdarî* û *Porta guhdarîkirinê* ew dawiya girêdanan e ku lê tê guhdarîkirin, û *Pêşkêşkarê armancê* û *Porta
armancê* ew in ku girêdan bo wir têne şandin. Şandina dinamîk armanc nîne.

## Girêdanên tomarkirî

Amûr > *Girêdanên tomarkirî* girêdanên hiştî yên her protokolê di qutiyekê de lîste dike. *Girêde* ya li binê
nîşankerê vedike, *Guhertin* wê diguherîne, *Zêde bike* yekê nû çêdike û *Jê bibe* wê radike. Guhertin dema tu bi
*OK* derkevî têne hiştin.

![Qutiya Girêdanên tomarkirî: pênc girêdan li ser SFTP, FTP, SMB û S3, her yek bi nav, protokol û pêşkêşkarê xwe](shots/saved-links.svg)

Amûr > *Qet bike*, `Alt+H`, girêdanekê digire; panelê ku wî nîşan dida dîsa dibe dîskê.
