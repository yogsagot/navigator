# Cron

Pêveka cron her tiştê ku li ser vê komputerê li gorî bernameyekê dixebite di paceyekê de nîşan dide: crontaba te ya
xwe, crontabên pergalê (`/etc/crontab` û `/etc/cron.d`), û demjimêrên systemd, yên pergalê û yên te.

## Pace

`Amûr > Pêvek > Karên cron û demjimêr...` wê vedike. Her rêz karek an demjimêrek e, ya ku dê pêşî bixebite li jor e:

| Stûn | Çi nîşan dide |
|---|---|
| *Ya bê* | Kengê dê cara din bixebite, ji bernameyê hatiye hesabkirin (ji bo demjimêrekê, wek ku systemd dibêje); `@reboot` ji bo karekî ku di destpêkê de dixebite |
| *Bername* | Bernameya cron (`*/15 * * * *`, `@daily`), an *demjimêr* |
| *Bikar* | Wek kîjan bikarhêner dixebite |
| *Ji* | `crontab` ji bo yên te, navê pelê pergalê, an yekeya demjimêrê (ji bo yên te *(ya te)*) |
| *Ferman* | Çi dixebite, an xizmeta ku demjimêrek dide destpêkirin |

Şîreta rêzekê dibêje ka demjimêr cara dawî kengê xebitî, û kar li ser kîjan rêza kîjan pelî ye. Karekî ku êdî li gorî
bernameya xwe naxebite, kêmreng tê nîşandan. `Ctrl+R` her tiştî dîsa dixwîne.

## Bişkojk

| Bişkojk | Çi dike |
|---|---|
| `F4`, `Enter` | *Guhertin*: crontaba te, an pelê pergalê yê ku kar tê de ye, di edîtora Navigator de |
| `Ins` | *Nû*: crontaba te di edîtorê de, bi rêzekê ku dibêje kar çawa tê nivîsandin |
| `F3` | *Tomar*: tomara xizmeta demjimêrekê, di nîşanderê de tê şopandin (cron derana karên xwe di tomara pergalê de dinivîse, an bi e-nameyê dişîne) |
| `F5` | *Nha bixebitîne*: xizmeta demjimêrekê niha dest pê dike; fermana karekî cron tê danîn ser rêza fermanê, da ku tu wê bixwînî û bixebitînî |

## Guhertina crontaba te

`F4` li ser yek ji karên te (an `Ins`) crontaba te di edîtorê de vedike. Gava tu wê tomar dikî (`F2`), bi `crontab` tê
sazkirin, û pace wê dîsa dixwîne. Heke cron wê qebûl neke (şaşiyek di bernameyekê de), tiştê ku cron got tê nîşandan
û tiştek naguhere: rêzê rast bike û dîsa tomar bike.

Crontabên pergalê wek ku hene vedibin; ji bo tomarkirina wan root hewce ye, ku edîtor pêşniyar dike (*Wek root*).
Demjimêr yekeyeke systemd e: wê di `Amûr > Pêvek > Xizmet` de biguherîne (`F4`).
